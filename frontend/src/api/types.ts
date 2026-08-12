export interface Branch {
  id: number
  name: string
  address?: string | null
  zone?: string | null
}

export interface Staff {
  id: number
  name: string
  email: string
  phone?: string | null
  role: 'admin' | 'encargado' | 'cajero' | 'panadero'
  branch_id?: number | null
  active: boolean
  hired_on: string
  branch?: Branch | null
}

export interface Customer {
  id: number
  name: string
  email?: string | null
  phone?: string | null
  notes?: string | null
  loyalty_points: number
  created_at: string
}

export interface Product {
  id: number
  sku: string
  name: string
  category: string
  unit: string
  stock_qty: number
  reorder_level: number
  unit_price: number
  cost_price: number
  image_seed?: string | null
  active: boolean
}

export interface OrderItem {
  id: number
  product_id: number
  qty: number
  unit_price: number
  subtotal: number
  product?: Product
}

export interface Order {
  id: number
  order_no: string
  customer_id?: number | null
  staff_id?: number | null
  branch_id?: number | null
  order_date: string
  status: 'pendiente' | 'en_horno' | 'completado' | 'cancelado'
  payment_method: string
  subtotal: number
  discount: number
  total: number
  items: OrderItem[]
  customer?: Customer | null
  staff?: Staff | null
  branch?: Branch | null
}

export interface DashboardSummary {
  today_sales: number
  today_orders: number
  week_sales: number[]
  week_labels: string[]
  low_stock: Product[]
  top_products: { name: string; qty: number }[]
  total_customers: number
  total_products: number
}
