<script setup lang="ts">
import type { Order } from '@/api/types'

defineProps<{ order: Order }>()

function formatMoney(n: number) {
  return `$${n.toFixed(2)}`
}
function formatDate(iso: string) {
  const d = new Date(iso)
  return d.toLocaleString('es-MX', { day: '2-digit', month: 'short', year: 'numeric', hour: '2-digit', minute: '2-digit' })
}
</script>

<template>
  <div class="ticket">
    <div class="ticket-edge ticket-edge-top" />
    <div class="ticket-body">
      <div class="ticket-head">
        <div class="ticket-brand">HORNO</div>
        <div class="ticket-sub">{{ order.branch?.name || 'Panadería' }}</div>
      </div>
      <div class="ticket-divider" />
      <div class="ticket-meta">
        <span>Ticket <b>#{{ order.order_no }}</b></span>
        <span>{{ formatDate(order.order_date) }}</span>
      </div>
      <div class="ticket-meta">
        <span>Atendió: {{ order.staff?.name || '—' }}</span>
        <span class="badge" :class="`badge-${order.status === 'completado' ? 'menta' : order.status === 'cancelado' ? 'paprika' : 'miel'}`">
          {{ order.status.replace('_', ' ') }}
        </span>
      </div>
      <div class="ticket-divider dashed" />
      <div class="ticket-items">
        <div v-for="item in order.items" :key="item.id" class="ticket-item">
          <span class="ticket-item-qty">{{ item.qty }}×</span>
          <span class="ticket-item-name">{{ item.product?.name || `#${item.product_id}` }}</span>
          <span class="ticket-item-price">{{ formatMoney(item.subtotal) }}</span>
        </div>
      </div>
      <div class="ticket-divider dashed" />
      <div class="ticket-row">
        <span>Subtotal</span><span>{{ formatMoney(order.subtotal) }}</span>
      </div>
      <div class="ticket-row" v-if="order.discount">
        <span>Descuento</span><span>-{{ formatMoney(order.discount) }}</span>
      </div>
      <div class="ticket-row ticket-total">
        <span>Total</span><span>{{ formatMoney(order.total) }}</span>
      </div>
      <div class="ticket-divider" />
      <div class="ticket-footer">
        <span>Pago: {{ order.payment_method }}</span>
        <span>¡Gracias por su compra!</span>
      </div>
    </div>
    <div class="ticket-edge ticket-edge-bottom" />
  </div>
</template>

<style scoped>
.ticket {
  width: 100%;
  max-width: 340px;
  margin: 0 auto;
  font-family: var(--font-mono);
  color: var(--crust);
}
.ticket-edge {
  height: 12px;
  background:
    linear-gradient(135deg, var(--masa) 25%, transparent 25%) -6px 0,
    linear-gradient(225deg, var(--masa) 25%, transparent 25%) -6px 0;
  background-size: 12px 12px;
  background-color: var(--white);
}
.ticket-edge-top { border-radius: 4px 4px 0 0; }
.ticket-edge-bottom { transform: rotate(180deg); border-radius: 4px 4px 0 0; }

.ticket-body {
  background: var(--white);
  padding: 22px 22px 16px;
  box-shadow: var(--shadow-lift);
}
.ticket-head { text-align: center; margin-bottom: 4px; }
.ticket-brand {
  font-family: var(--font-display);
  font-weight: 800;
  font-size: 1.5rem;
  letter-spacing: 0.14em;
}
.ticket-sub { font-size: 0.75rem; color: var(--trigo); margin-top: 2px; }

.ticket-divider { height: 1px; background: var(--masa-line); margin: 12px 0; }
.ticket-divider.dashed {
  height: 0;
  border-top: 1.5px dashed var(--masa-line);
  background: none;
}

.ticket-meta {
  display: flex;
  justify-content: space-between;
  font-size: 0.76rem;
  color: var(--crust-soft);
  margin: 4px 0;
}

.ticket-items { display: flex; flex-direction: column; gap: 6px; }
.ticket-item {
  display: grid;
  grid-template-columns: 32px 1fr auto;
  gap: 6px;
  font-size: 0.82rem;
}
.ticket-item-qty { color: var(--ember); font-weight: 600; }
.ticket-item-name { color: var(--crust); }
.ticket-item-price { text-align: right; }

.ticket-row {
  display: flex;
  justify-content: space-between;
  font-size: 0.85rem;
  padding: 2px 0;
  color: var(--crust-soft);
}
.ticket-total {
  font-size: 1.05rem;
  font-weight: 700;
  color: var(--crust);
  padding-top: 6px;
}

.ticket-footer {
  display: flex;
  justify-content: space-between;
  font-size: 0.7rem;
  color: var(--trigo);
  margin-top: 10px;
  text-transform: uppercase;
  letter-spacing: 0.04em;
}
</style>
