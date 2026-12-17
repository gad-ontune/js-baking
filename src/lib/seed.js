/** Default business profile and configuration. No business records are bundled. */

export const DEFAULT_CONFIG = {
  inventoryCategories: [
    'Baking Ingredients',
    'Fruits & Juice Ingredients',
    'Packaging Materials',
    'Finished Products',
    'Cleaning & Supplies',
  ],
  productCategories: ['Cakes', 'Cupcakes', 'Cake Slices', 'Fresh Juices', 'Bottled Juices', 'Other'],
  expenseCategories: [
    'Electricity',
    'Water',
    'Rent',
    'Salaries & Wages',
    'Transport',
    'Internet',
    'Cleaning Supplies',
    'Repairs & Maintenance',
    'Other',
  ],
  paymentMethods: ['Cash', 'M-Pesa', 'Bank Transfer', 'Other'],
  units: ['kg', 'g', 'L', 'ml', 'Pieces', 'Packets', 'Boxes', 'Bottles'],
  movementTypes: ['Purchase', 'Sale', 'Adjustment', 'Wastage', 'Opening Stock', 'Other'],
}

export function createSeedData() {
  return {
    business: {
      name: 'JS Baking House',
      tagline: 'Cakes, juices & everyday goodness',
      phone: '+254 712 345 678',
      email: 'hello@jsbakinghouse.co.ke',
      location: 'Westlands, Nairobi, Kenya',
      currency: 'KES',
      expiryWarningDays: 14,
      openingInfo: 'Open Monday to Saturday · 7:00 AM – 7:00 PM',
      logoText: 'JSBH',
    },
    config: structuredClone(DEFAULT_CONFIG),
    users: [],
    sessionUserId: null,
    sessionLastActive: null,
    inventory: [],
    movements: [],
    suppliers: [],
    purchases: [],
    products: [],
    sales: [],
    expenses: [],
    production: [],
    auditLogs: [],
  }
}
