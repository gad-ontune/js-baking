import asyncio
import logging
from contextlib import asynccontextmanager, suppress

from pathlib import Path

from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse, JSONResponse
from fastapi.staticfiles import StaticFiles

from .alerting import alerting_configured
from .audit import verify_chain
from .config import settings
from .database import SessionLocal, init_db
from .routers import audit, auth, business, users

logger = logging.getLogger('jsbh.api')

MAX_BODY_BYTES = 1024 * 1024

API_SECURITY_HEADERS = {
    'X-Content-Type-Options': 'nosniff',
    'X-Frame-Options': 'DENY',
    'Referrer-Policy': 'no-referrer',
    'Permissions-Policy': 'camera=(), microphone=(), geolocation=(), payment=()',
    'Content-Security-Policy': "default-src 'none'; frame-ancestors 'none'; base-uri 'none'",
}


async def _audit_integrity_check_loop() -> None:
    """Periodically verify the hash chain so tampering is not only found on demand."""
    interval_seconds = max(1, settings.audit_check_interval_minutes) * 60
    while True:
        await asyncio.sleep(interval_seconds)
        try:
            with SessionLocal() as db:
                result = verify_chain(db)
            if not result['valid']:
                logger.error('Audit chain verification failed at sequence %s', result['first_invalid_sequence'])
        except Exception:
            logger.exception('Scheduled audit chain verification failed')


@asynccontextmanager
async def lifespan(app: FastAPI):
    init_db()
    checker = None
    if settings.is_production and alerting_configured():
        checker = asyncio.create_task(_audit_integrity_check_loop())
    try:
        yield
    finally:
        if checker is not None:
            checker.cancel()
            with suppress(asyncio.CancelledError):
                await checker


def create_app() -> FastAPI:
    production = settings.is_production
    app = FastAPI(
        title=settings.app_name,
        version='1.0.0',
        lifespan=lifespan,
        docs_url=None if production else '/docs',
        redoc_url=None if production else '/redoc',
        openapi_url=None if production else '/openapi.json',
    )

    app.add_middleware(
        CORSMiddleware,
        allow_origins=settings.cors_origin_list,
        allow_credentials=True,
        allow_methods=['GET', 'POST', 'PATCH', 'DELETE', 'OPTIONS'],
        allow_headers=['Content-Type', 'X-CSRF-Token', 'X-Request-ID'],
    )

    @app.middleware('http')
    async def limit_request_body(request: Request, call_next):
        declared = request.headers.get('content-length')
        if declared and declared.isdigit() and int(declared) > MAX_BODY_BYTES:
            return JSONResponse(status_code=413, content={'detail': 'Request body too large.'})

        chunks: list[bytes] = []
        size = 0
        async for chunk in request.stream():
            size += len(chunk)
            if size > MAX_BODY_BYTES:
                return JSONResponse(status_code=413, content={'detail': 'Request body too large.'})
            chunks.append(chunk)
        request._body = b''.join(chunks)
        return await call_next(request)

    @app.middleware('http')
    async def security_headers(request: Request, call_next):
        response = await call_next(request)
        for name, value in API_SECURITY_HEADERS.items():
            response.headers.setdefault(name, value)
        if request.url.path.startswith(settings.api_prefix):
            response.headers['Cache-Control'] = 'no-store'
        if production:
            response.headers.setdefault(
                'Strict-Transport-Security',
                'max-age=31536000; includeSubDomains',
            )
        return response

    @app.exception_handler(RequestValidationError)
    async def validation_error_handler(request: Request, exc: RequestValidationError) -> JSONResponse:
        # Return field names and messages only. Never echo submitted values:
        # login payloads contain passwords.
        errors = [
            {
                'field': '.'.join(str(part) for part in error['loc'][1:]) or 'body',
                'message': error['msg'],
            }
            for error in exc.errors()
        ]
        return JSONResponse(
            status_code=422,
            content={'detail': 'Invalid request.', 'errors': errors},
        )

    @app.exception_handler(Exception)
    async def unhandled_error_handler(request: Request, exc: Exception) -> JSONResponse:
        logger.exception('Unhandled API error on %s', request.url.path)
        return JSONResponse(status_code=500, content={'detail': 'Internal server error.'})

    app.include_router(auth.router, prefix=settings.api_prefix)
    app.include_router(users.router, prefix=settings.api_prefix)
    app.include_router(audit.router, prefix=settings.api_prefix)
    app.include_router(business.router, prefix=settings.api_prefix)

    @app.get('/health', tags=['system'])
    def health() -> dict[str, str]:
        return {'status': 'ok'}

    dist = Path(__file__).resolve().parents[2] / 'dist'
    if dist.is_dir():
        assets = dist / 'assets'
        if assets.is_dir():
            app.mount('/assets', StaticFiles(directory=assets), name='assets')

        @app.get('/{full_path:path}', include_in_schema=False)
        def spa(full_path: str):
            if full_path.startswith('api/'):
                return JSONResponse(status_code=404, content={'detail': 'Not found.'})
            candidate = (dist / full_path).resolve()
            if full_path and candidate.is_file() and dist in candidate.parents:
                return FileResponse(candidate)
            return FileResponse(dist / 'index.html')

    return app


app = create_app()
