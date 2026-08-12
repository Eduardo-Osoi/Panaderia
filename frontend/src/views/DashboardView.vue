<script setup lang="ts">
import { ref, onMounted, computed } from 'vue'
import { api } from '@/api/client'
import type { DashboardSummary } from '@/api/types'
import StatCard from '@/components/StatCard.vue'
import Icon from '@/components/Icon.vue'
import { Bar, Doughnut } from 'vue-chartjs'
import {
  Chart as ChartJS,
  Title,
  Tooltip,
  Legend,
  BarElement,
  CategoryScale,
  LinearScale,
  ArcElement,
} from 'chart.js'

ChartJS.register(Title, Tooltip, Legend, BarElement, CategoryScale, LinearScale, ArcElement)

const summary = ref<DashboardSummary | null>(null)
const loading = ref(true)

onMounted(async () => {
  try {
    const { data } = await api.get('/dashboard/summary')
    summary.value = data
  } finally {
    loading.value = false
  }
})

const barData = computed(() => ({
  labels: summary.value?.week_labels || [],
  datasets: [
    {
      label: 'Ventas',
      data: summary.value?.week_sales || [],
      backgroundColor: '#BF4E30',
      borderRadius: 6,
      maxBarThickness: 36,
    },
  ],
}))

const barOptions = {
  responsive: true,
  maintainAspectRatio: false,
  plugins: { legend: { display: false } },
  scales: {
    x: { grid: { display: false } },
    y: { grid: { color: '#E4D2B4' }, ticks: { callback: (v: any) => `$${v}` } },
  },
}

const donutColors = ['#BF4E30', '#E3A23C', '#8A7256', '#5B8266', '#9C3D24']
const donutData = computed(() => ({
  labels: (summary.value?.top_products || []).map((p) => p.name),
  datasets: [
    {
      data: (summary.value?.top_products || []).map((p) => p.qty),
      backgroundColor: donutColors,
      borderWidth: 0,
    },
  ],
}))
const donutOptions = {
  responsive: true,
  maintainAspectRatio: false,
  plugins: { legend: { position: 'bottom' as const, labels: { boxWidth: 10, font: { size: 11 } } } },
}

function money(n: number) {
  return `$${n.toLocaleString('es-MX', { minimumFractionDigits: 2, maximumFractionDigits: 2 })}`
}
</script>

<template>
  <div>
    <header class="page-header">
      <div>
        <h1>Buen día{{ summary ? '' : '' }} 🥐</h1>
        <p class="page-sub">Así va tu panadería hoy.</p>
      </div>
    </header>

    <div v-if="loading" class="loading-state">Cargando el panel…</div>

    <template v-else-if="summary">
      <div class="stats-grid">
        <StatCard label="Ventas de hoy" :value="money(summary.today_sales)" icon="cash" accent="ember" />
        <StatCard label="Pedidos de hoy" :value="String(summary.today_orders)" icon="orders" accent="miel" />
        <StatCard label="Clientes registrados" :value="String(summary.total_customers)" icon="customers" accent="menta" />
        <StatCard label="Productos activos" :value="String(summary.total_products)" icon="inventory" accent="ember" />
      </div>

      <div class="panels-grid">
        <div class="card panel">
          <h3>Ventas de los últimos 7 días</h3>
          <div class="chart-wrap">
            <Bar :data="barData" :options="barOptions" />
          </div>
        </div>

        <div class="card panel">
          <h3>Productos más vendidos</h3>
          <div class="chart-wrap donut-wrap">
            <Doughnut v-if="summary.top_products.length" :data="donutData" :options="donutOptions" />
            <p v-else class="empty-msg">Aún no hay suficientes ventas.</p>
          </div>
        </div>
      </div>

      <div class="card low-stock-panel">
        <div class="panel-head">
          <h3>Inventario que necesita reabasto</h3>
          <router-link to="/inventario" class="btn btn-secondary">Ver inventario</router-link>
        </div>
        <div v-if="summary.low_stock.length === 0" class="empty-msg">
          Todo el inventario está en buen nivel. 🎉
        </div>
        <div v-else class="low-stock-list">
          <div v-for="p in summary.low_stock" :key="p.id" class="low-stock-row">
            <div class="ls-icon"><Icon name="alert" :size="16" /></div>
            <div class="ls-name">{{ p.name }}</div>
            <div class="ls-qty">{{ p.stock_qty }} {{ p.unit }} <span class="ls-min">(mínimo {{ p.reorder_level }})</span></div>
          </div>
        </div>
      </div>
    </template>
  </div>
</template>

<style scoped>
.page-header { margin-bottom: 24px; }
.page-header h1 { font-size: 1.8rem; }
.page-sub { color: var(--trigo); margin-top: 4px; }

.loading-state { color: var(--trigo); padding: 40px 0; }

.stats-grid {
  display: grid;
  grid-template-columns: repeat(4, 1fr);
  gap: 16px;
  margin-bottom: 20px;
}
@media (max-width: 900px) { .stats-grid { grid-template-columns: repeat(2, 1fr); } }

.panels-grid {
  display: grid;
  grid-template-columns: 1.6fr 1fr;
  gap: 16px;
  margin-bottom: 20px;
}
@media (max-width: 900px) { .panels-grid { grid-template-columns: 1fr; } }

.panel { padding: 22px; }
.panel h3 { font-size: 1rem; margin-bottom: 16px; }
.chart-wrap { height: 260px; }
.donut-wrap { display: flex; align-items: center; justify-content: center; }

.low-stock-panel { padding: 22px; }
.panel-head { display: flex; justify-content: space-between; align-items: center; margin-bottom: 14px; }
.panel-head h3 { font-size: 1rem; }

.low-stock-list { display: flex; flex-direction: column; gap: 4px; }
.low-stock-row {
  display: grid;
  grid-template-columns: 32px 1fr auto;
  align-items: center;
  padding: 10px 6px;
  border-bottom: 1px solid var(--masa-line);
}
.low-stock-row:last-child { border-bottom: none; }
.ls-icon { color: var(--paprika); }
.ls-name { font-weight: 600; font-size: 0.9rem; }
.ls-qty { font-family: var(--font-mono); font-size: 0.82rem; color: var(--paprika); }
.ls-min { color: var(--trigo); }

.empty-msg { color: var(--trigo); font-size: 0.9rem; padding: 12px 0; }
</style>
