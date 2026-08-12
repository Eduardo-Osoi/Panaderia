<script setup lang="ts">
import { ref, onMounted, computed } from 'vue'
import { api } from '@/api/client'
import type { Product, Customer, Order } from '@/api/types'
import Icon from '@/components/Icon.vue'
import Modal from '@/components/Modal.vue'
import ReceiptTicket from '@/components/ReceiptTicket.vue'

const products = ref<Product[]>([])
const customers = ref<Customer[]>([])
const orders = ref<Order[]>([])
const loading = ref(true)
const search = ref('')
const category = ref('Todos')

const cart = ref<{ product: Product; qty: number }[]>([])
const selectedCustomer = ref<number | ''>('')
const paymentMethod = ref('efectivo')
const discount = ref(0)
const placing = ref(false)
const placeError = ref('')

const showReceipt = ref(false)
const activeOrder = ref<Order | null>(null)
const activeTab = ref<'pos' | 'history'>('pos')

async function loadAll() {
  loading.value = true
  const [p, c, o] = await Promise.all([
    api.get('/products'),
    api.get('/customers'),
    api.get('/orders', { params: { limit: 60 } }),
  ])
  products.value = p.data
  customers.value = c.data
  orders.value = o.data
  loading.value = false
}
onMounted(loadAll)

const categories = computed(() => ['Todos', ...new Set(products.value.map((p) => p.category))])

const filteredProducts = computed(() =>
  products.value.filter((p) => {
    const matchQ = p.name.toLowerCase().includes(search.value.toLowerCase())
    const matchC = category.value === 'Todos' || p.category === category.value
    return matchQ && matchC && p.active
  }),
)

function addToCart(product: Product) {
  const existing = cart.value.find((c) => c.product.id === product.id)
  if (existing) {
    if (existing.qty < product.stock_qty) existing.qty++
  } else {
    if (product.stock_qty > 0) cart.value.push({ product, qty: 1 })
  }
}
function changeQty(productId: number, delta: number) {
  const line = cart.value.find((c) => c.product.id === productId)
  if (!line) return
  line.qty += delta
  if (line.qty <= 0) {
    cart.value = cart.value.filter((c) => c.product.id !== productId)
  }
}
function removeFromCart(productId: number) {
  cart.value = cart.value.filter((c) => c.product.id !== productId)
}

const cartSubtotal = computed(() =>
  cart.value.reduce((sum, l) => sum + l.product.unit_price * l.qty, 0),
)
const cartTotal = computed(() => Math.max(cartSubtotal.value - discount.value, 0))

async function placeOrder() {
  if (cart.value.length === 0) return
  placing.value = true
  placeError.value = ''
  try {
    const { data } = await api.post('/orders', {
      customer_id: selectedCustomer.value || null,
      payment_method: paymentMethod.value,
      discount: discount.value,
      items: cart.value.map((l) => ({ product_id: l.product.id, qty: l.qty })),
    })
    activeOrder.value = data
    showReceipt.value = true
    cart.value = []
    discount.value = 0
    selectedCustomer.value = ''
    await loadAll()
  } catch (e: any) {
    placeError.value = e.response?.data?.detail || 'No se pudo generar el pedido'
  } finally {
    placing.value = false
  }
}

function viewOrder(order: Order) {
  activeOrder.value = order
  showReceipt.value = true
}

const statusLabels: Record<string, string> = {
  pendiente: 'Pendiente',
  en_horno: 'En horno',
  completado: 'Completado',
  cancelado: 'Cancelado',
}
const statusBadge: Record<string, string> = {
  pendiente: 'badge-miel',
  en_horno: 'badge-ember',
  completado: 'badge-menta',
  cancelado: 'badge-paprika',
}

async function updateStatus(order: Order, status: string) {
  const { data } = await api.patch(`/orders/${order.id}/status`, { status })
  const idx = orders.value.findIndex((o) => o.id === order.id)
  if (idx !== -1) orders.value[idx] = data
}

function money(n: number) {
  return `$${n.toFixed(2)}`
}
</script>

<template>
  <div>
    <header class="page-header">
      <div>
        <h1>Pedidos</h1>
        <p class="page-sub">Levanta pedidos en el punto de venta y consulta el historial.</p>
      </div>
      <div class="tabs">
        <button class="tab" :class="{ active: activeTab === 'pos' }" @click="activeTab = 'pos'">
          Nuevo pedido
        </button>
        <button class="tab" :class="{ active: activeTab === 'history' }" @click="activeTab = 'history'">
          Historial
        </button>
      </div>
    </header>

    <div v-if="loading" class="loading-state">Cargando…</div>

    <!-- POS -->
    <div v-else-if="activeTab === 'pos'" class="pos-grid">
      <div class="pos-catalog">
        <div class="catalog-controls">
          <div class="search-box">
            <Icon name="search" :size="16" />
            <input v-model="search" class="input search-input" placeholder="Buscar producto…" />
          </div>
          <select v-model="category" class="input cat-select">
            <option v-for="c in categories" :key="c" :value="c">{{ c }}</option>
          </select>
        </div>

        <div class="product-grid">
          <button
            v-for="p in filteredProducts"
            :key="p.id"
            class="product-tile"
            :disabled="p.stock_qty <= 0"
            @click="addToCart(p)"
          >
            <div class="tile-top">
              <span class="badge badge-neutral">{{ p.category }}</span>
              <span v-if="p.stock_qty <= p.reorder_level" class="badge badge-paprika">bajo</span>
            </div>
            <div class="tile-name">{{ p.name }}</div>
            <div class="tile-bottom">
              <span class="tile-price">{{ money(p.unit_price) }}</span>
              <span class="tile-stock">{{ p.stock_qty }} {{ p.unit }}</span>
            </div>
          </button>
        </div>
      </div>

      <aside class="pos-cart card">
        <h3>Ticket actual</h3>
        <div v-if="cart.length === 0" class="cart-empty">
          <Icon name="orders" :size="28" />
          <p>Agrega productos para armar el pedido.</p>
        </div>
        <div v-else class="cart-list">
          <div v-for="line in cart" :key="line.product.id" class="cart-line">
            <div class="cart-line-info">
              <div class="cart-line-name">{{ line.product.name }}</div>
              <div class="cart-line-price">{{ money(line.product.unit_price) }} c/u</div>
            </div>
            <div class="cart-line-qty">
              <button class="qty-btn" @click="changeQty(line.product.id, -1)">−</button>
              <span>{{ line.qty }}</span>
              <button class="qty-btn" @click="changeQty(line.product.id, 1)">+</button>
            </div>
            <button class="btn btn-ghost icon-btn" @click="removeFromCart(line.product.id)">
              <Icon name="trash" :size="14" />
            </button>
          </div>
        </div>

        <div class="cart-config">
          <label class="field">
            <span>Cliente (opcional)</span>
            <select v-model="selectedCustomer" class="input">
              <option value="">Cliente de mostrador</option>
              <option v-for="c in customers" :key="c.id" :value="c.id">{{ c.name }}</option>
            </select>
          </label>
          <label class="field">
            <span>Método de pago</span>
            <select v-model="paymentMethod" class="input">
              <option value="efectivo">Efectivo</option>
              <option value="tarjeta">Tarjeta</option>
              <option value="transferencia">Transferencia</option>
            </select>
          </label>
          <label class="field">
            <span>Descuento ($)</span>
            <input v-model.number="discount" type="number" min="0" class="input" />
          </label>
        </div>

        <div class="cart-totals">
          <div class="cart-row"><span>Subtotal</span><span>{{ money(cartSubtotal) }}</span></div>
          <div class="cart-row total"><span>Total</span><span>{{ money(cartTotal) }}</span></div>
        </div>

        <p v-if="placeError" class="error-msg">{{ placeError }}</p>

        <button class="btn btn-primary place-btn" :disabled="cart.length === 0 || placing" @click="placeOrder">
          {{ placing ? 'Generando…' : 'Cobrar y generar ticket' }}
        </button>
      </aside>
    </div>

    <!-- HISTORY -->
    <div v-else class="card orders-table-wrap">
      <table>
        <thead>
          <tr>
            <th>Ticket</th>
            <th>Fecha</th>
            <th>Cliente</th>
            <th>Sucursal</th>
            <th>Total</th>
            <th>Estado</th>
            <th></th>
          </tr>
        </thead>
        <tbody>
          <tr v-for="o in orders" :key="o.id">
            <td class="mono">#{{ o.order_no }}</td>
            <td>{{ new Date(o.order_date).toLocaleDateString('es-MX') }}</td>
            <td>{{ o.customer?.name || 'Mostrador' }}</td>
            <td>{{ o.branch?.name || '—' }}</td>
            <td class="mono">{{ money(o.total) }}</td>
            <td>
              <select
                class="status-select"
                :class="statusBadge[o.status]"
                :value="o.status"
                @change="updateStatus(o, ($event.target as HTMLSelectElement).value)"
              >
                <option v-for="(label, key) in statusLabels" :key="key" :value="key">{{ label }}</option>
              </select>
            </td>
            <td>
              <button class="btn btn-secondary" @click="viewOrder(o)">Ver ticket</button>
            </td>
          </tr>
        </tbody>
      </table>
    </div>

    <Modal v-if="showReceipt && activeOrder" title="Ticket de venta" @close="showReceipt = false">
      <ReceiptTicket :order="activeOrder" />
    </Modal>
  </div>
</template>

<style scoped>
.page-header {
  display: flex;
  justify-content: space-between;
  align-items: flex-end;
  margin-bottom: 22px;
  gap: 16px;
  flex-wrap: wrap;
}
.page-header h1 { font-size: 1.8rem; }
.page-sub { color: var(--trigo); margin-top: 4px; }

.tabs { display: flex; gap: 4px; background: var(--masa-panel); padding: 4px; border-radius: var(--radius-sm); }
.tab {
  border: none;
  background: transparent;
  padding: 8px 16px;
  border-radius: 6px;
  font-weight: 600;
  font-size: 0.85rem;
  color: var(--trigo);
  cursor: pointer;
}
.tab.active { background: var(--white); color: var(--crust); box-shadow: var(--shadow-soft); }

.loading-state { color: var(--trigo); padding: 40px 0; }

.pos-grid {
  display: grid;
  grid-template-columns: 1fr 340px;
  gap: 20px;
  align-items: start;
}
@media (max-width: 980px) { .pos-grid { grid-template-columns: 1fr; } }

.catalog-controls { display: flex; gap: 10px; margin-bottom: 16px; }
.search-box {
  flex: 1;
  display: flex;
  align-items: center;
  gap: 8px;
  background: var(--white);
  border: 1.5px solid var(--masa-line);
  border-radius: var(--radius-sm);
  padding: 0 12px;
  color: var(--trigo);
}
.search-input { border: none; padding: 10px 0; }
.search-input:focus { outline: none; }
.cat-select { width: 170px; }

.product-grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(170px, 1fr));
  gap: 12px;
}
.product-tile {
  text-align: left;
  background: var(--white);
  border: 1px solid var(--masa-line);
  border-radius: var(--radius-md);
  padding: 14px;
  cursor: pointer;
  transition: transform 0.1s ease, box-shadow 0.1s ease;
  display: flex;
  flex-direction: column;
  gap: 10px;
}
.product-tile:hover:not(:disabled) { transform: translateY(-2px); box-shadow: var(--shadow-soft); border-color: var(--ember); }
.product-tile:disabled { opacity: 0.45; cursor: not-allowed; }
.tile-top { display: flex; justify-content: space-between; }
.tile-name { font-weight: 700; font-size: 0.92rem; line-height: 1.3; }
.tile-bottom { display: flex; justify-content: space-between; align-items: baseline; }
.tile-price { font-family: var(--font-mono); font-weight: 600; color: var(--ember-dark); }
.tile-stock { font-size: 0.72rem; color: var(--trigo); }

.pos-cart { padding: 20px; position: sticky; top: 20px; }
.pos-cart h3 { margin-bottom: 12px; }
.cart-empty { text-align: center; color: var(--trigo); padding: 30px 10px; display: flex; flex-direction: column; align-items: center; gap: 10px; font-size: 0.85rem; }
.cart-list { display: flex; flex-direction: column; gap: 10px; max-height: 240px; overflow-y: auto; margin-bottom: 14px; }
.cart-line { display: grid; grid-template-columns: 1fr auto auto; align-items: center; gap: 8px; }
.cart-line-name { font-size: 0.86rem; font-weight: 600; }
.cart-line-price { font-size: 0.72rem; color: var(--trigo); }
.cart-line-qty { display: flex; align-items: center; gap: 6px; font-family: var(--font-mono); font-size: 0.85rem; }
.qty-btn {
  width: 22px; height: 22px; border-radius: 6px; border: 1px solid var(--masa-line);
  background: var(--masa-panel); cursor: pointer; font-weight: 700; color: var(--crust);
}
.icon-btn { padding: 6px; color: var(--paprika); }

.cart-config { display: flex; flex-direction: column; gap: 10px; border-top: 1px dashed var(--masa-line); padding-top: 14px; margin-top: 4px; }
.field { display: flex; flex-direction: column; gap: 4px; font-size: 0.78rem; font-weight: 600; color: var(--crust-soft); }

.cart-totals { border-top: 1px dashed var(--masa-line); margin-top: 14px; padding-top: 12px; }
.cart-row { display: flex; justify-content: space-between; font-size: 0.86rem; padding: 3px 0; color: var(--crust-soft); }
.cart-row.total { font-weight: 700; font-size: 1.1rem; color: var(--crust); font-family: var(--font-display); }

.place-btn { width: 100%; margin-top: 14px; padding: 12px; }
.error-msg { background: var(--paprika-soft); color: var(--paprika); padding: 8px; border-radius: var(--radius-sm); font-size: 0.78rem; margin-top: 10px; }

.orders-table-wrap { overflow-x: auto; }
.status-select {
  border: none;
  border-radius: 999px;
  padding: 4px 10px;
  font-size: 0.75rem;
  font-weight: 600;
  font-family: var(--font-mono);
  cursor: pointer;
}
</style>
