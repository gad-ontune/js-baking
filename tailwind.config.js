/** @type {import('tailwindcss').Config} */
export default {
  content: ['./index.html', './src/**/*.{js,jsx}'],
  theme: {
    extend: {
      fontFamily: {
        sans: ['"Plus Jakarta Sans"', 'ui-sans-serif', 'system-ui', 'sans-serif'],
        display: ['Fraunces', 'Georgia', 'serif'],
      },
      colors: {
        canvas: '#F4F7FB',
        ink: '#241E1A',
        muted: '#7A6F66',
        line: '#E3E8EF',
        chocolate: {
          50: '#F8F3F1',
          100: '#EFE7E3',
          700: '#5A3426',
          800: '#3F231A',
          900: '#2C1812',
          950: '#1E100C',
        },
        bakery: {
          50: '#FBF5EE',
          100: '#F5E7D6',
          200: '#EBCBAE',
          300: '#DDA981',
          400: '#CB8659',
          500: '#B66D3F',
          600: '#9D5630',
          700: '#7F4328',
          800: '#673926',
          900: '#553123',
        },
        leaf: {
          50: '#EFF8F3',
          100: '#D9EFE3',
          500: '#2E8B62',
          600: '#24704E',
          700: '#1C583E',
        },
      },
      boxShadow: {
        card: '8px 8px 18px rgba(166, 180, 200, 0.35), -8px -8px 18px rgba(255,255,255,0.95)',
        lift: '12px 12px 24px rgba(166, 180, 200, 0.38), -10px -10px 22px rgba(255,255,255,0.96)',
        neu: '6px 6px 14px rgba(166, 180, 200, 0.35), -6px -6px 14px rgba(255,255,255,0.95)',
        'neu-sm': '4px 4px 10px rgba(166, 180, 200, 0.30), -4px -4px 10px rgba(255,255,255,0.95)',
        'neu-inset': 'inset 4px 4px 8px rgba(166, 180, 200, 0.30), inset -4px -4px 8px rgba(255,255,255,0.9)',
        'neu-press': 'inset 3px 3px 7px rgba(166, 180, 200, 0.35), inset -3px -3px 7px rgba(255,255,255,0.75)',
      },
      borderRadius: {
        xl: '0.9rem',
        '2xl': '1.25rem',
      },
      keyframes: {
        'fade-in': {
          from: { opacity: '0', transform: 'translateY(6px)' },
          to: { opacity: '1', transform: 'translateY(0)' },
        },
        'slide-in': {
          from: { transform: 'translateX(100%)' },
          to: { transform: 'translateX(0)' },
        },
      },
      animation: {
        'fade-in': 'fade-in 0.35s ease-out both',
        'slide-in': 'slide-in 0.25s ease-out both',
      },
    },
  },
  plugins: [],
}
