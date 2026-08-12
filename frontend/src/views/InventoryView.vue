<script setup lang="ts">
import { ref, onMounted, reactive, computed } from 'vue'
import { api } from '@/api/client'
import type { Product } from '@/api/types'
import Icon from '@/components/Icon.vue'
import Modal from '@/components/Modal.vue'

const products = ref<Product[]>([])
const loading = ref(true)
const search = ref('')
const showForm = ref(false)
const editing = ref<Product | null>(null)
const saveError = ref('')
const saving = ref(false)

const emptyForm = () => ({
  sku: '', name: '', category: 'Pan', unit: 'pieza',
  stock_qty: 0, reorder_level: 10, unit_price: 0, cost_price: 0, active: true,
})
const form = reactive(emptyForm())

async function load() {
  loading.value = true
  const { data } = await api.get('/products')
  products.value = data
  loading.value = false
}
onMounted(load)

const filtered = computed(() =>
  products.value.filter((p) => p.name.toLowerCase().includes(search.value.toLowerCase())),
)

function openCreate() {
  editing.value = null
  Object.assign(form, emptyForm())
  saveError.value = ''
  showForm.value = true
}
function openEdit(p: Product) {
  editing.value = p
  Object.assign(form, p)
  saveError.value = ''
  showForm.value = true
}

async function save() {
  saving.value = true
  saveError.value = ''
  try {
    if (editing.value) {
      await api.put(`/products/${editing.value.id}`, form)
    } else {
      await api.post('/products', form)
    }
    showForm.value = false
    await load()
  } catch (e: any) {
    saveError.value = e.response?.data?.detail || 'No se pudo guardar el producto'
  } finally {
    saving.value = false
  }
}

async function remove(p: Product) {
  if (!confirm(`¿Eliminar "${p.name}" del inventario?`)) return
  await api.delete(`/products/${p.id}`)
  await load()
}

function money(n: number) {
  return `$${n.toFixed(2)}`
}
</script>

<template>
  <div>
    <header class="page-header">
      <div>
        <h1>Inventario</h1>
        <p class="page-sub">Controla existencias, precios y niveles de reabasto.</p>
      </div>
      <button class="btn btn-primary" @click="openCreate">
        <Icon name="plus" :size="16" /> Nuevo producto
      </button>
    </header>

    <div class="toolbar">
      <div class="search-box">
        <Icon name="search" :size="16" />
        <input v-model="search" class="input search-input" placeholder="Buscar producto…" />
      </div>
    </div>

    <div v-if="loading" class="loading-state">Cargando inventario…</div>

    <div v-else class="card table-wrap">
      <table>
        <thead>
          <tr>
            <th>SKU</th>
            <th>Producto</th>
            <th>Categoría</th>
            <th>Existencia</th>
            <th>Precio</th>
            <th>Costo</th>
            <th></th>
          </tr>
        </thead>
        <tbody>
          <tr v-for="p in filtered" :key="p.id">
            <td class="mono">{{ p.sku }}</td>
            <td>
              <div class="prod-name">{{ p.name }}</div>
            </td>
            <td><span class="badge badge-neutral">{{ p.category }}</span></td>
            <td>
              <span class="mono" :class="{ low: p.stock_qty <= p.reorder_level }">
                {{ p.stock_qty }} {{ p.unit }}
              </span>
              <span v-if="p.stock_qty <= p.reorder_level" class="badge badge-paprika">reabastecer</span>
            </td>
            <td class="mono">{{ money(p.unit_price) }}</td>
            <td class="mono">{{ money(p.cost_price) }}</td>
            <td class="row-actions">
              <button class="btn btn-ghost icon-btn" @click="openEdit(p)"><Icon name="edit" :size="15" /></button>
              <button class="btn btn-ghost icon-btn danger" @click="remove(p)"><Icon name="trash" :size="15" /></button>
            </td>
          </tr>
        </tbody>
      </table>
    </div>

    <Modal v-if="showForm" :title="editing ? 'Editar producto' : 'Nuevo producto'" @close="showForm = false">
      <form class="form-grid" @submit.prevent="save">
        <label class="field span-2">
          <span>Nombre</span>
          <input v-model="form.name" class="input" required />
        </label>
        <label class="field">
          <span>SKU</span>
          <input v-model="form.sku" class="input" required :disabled="!!editing" />
        </label>
        <label class="field">
          <span>Categoría</span>
          <select v-model="form.category" class="input">
            <option>Pan</option>
            <option>Pastelería</option>
            <option>Bebidas</option>
            <option>Insumos</option>
          </select>
        </label>
        <label class="field">
          <span>Unidad</span>
          <input v-model="form.unit" class="input" placeholder="pieza, kg, taza…" />
        </label>
        <label class="field">
          <span>Existencia</span>
          <input v-model.number="form.stock_qty" type="number" step="0.1" class="input" />
        </label>
        <label class="field">
          <span>Nivel mínimo</span>
          <input v-model.number="form.reorder_level" type="number" step="0.1" class="input" />
        </label>
        <label class="field">
          <span>Precio de venta</span>
          <input v-model.number="form.unit_price" type="number" step="0.5" class="input" />
        </label>
        <label class="field">
          <span>Costo</span>
          <input v-model.number="form.cost_price" type="number" step="0.5" class="input" />
        </label>

        <p v-if="saveError" class="error-msg span-2">{{ saveError }}</p>

        <div class="form-actions span-2">
          <button type="button" class="btn btn-secondary" @click="showForm = false">Cancelar</button>
          <button type="submit" class="btn btn-primary" :disabled="saving">
            {{ saving ? 'Guardando…' : 'Guardar producto' }}
          </button>
        </div>
      </form>
    </Modal>
  </div>
</template>

<style scoped>
.page-header { display: flex; justify-content: space-between; align-items: flex-end; margin-bottom: 22px; gap: 16px; flex-wrap: wrap; }
.page-header h1 { font-size: 1.8rem; }
.page-sub { color: var(--trigo); margin-top: 4px; }

.toolbar { margin-bottom: 16px; }
.search-box {
  max-width: 320px;
  display: flex; align-items: center; gap: 8px;
  background: var(--white); border: 1.5px solid var(--masa-line);
  border-radius: var(--radius-sm); padding: 0 12px; color: var(--trigo);
}
.search-input { border: none; padding: 10px 0; }
.search-input:focus { outline: none; }

.loading-state { color: var(--trigo); padding: 40px 0; }
.table-wrap { overflow-x: auto; }
.prod-name { font-weight: 600; }
.low { color: var(--paprika); font-weight: 700; }
.row-actions { display: flex; gap: 4px; }
.icon-btn { padding: 6px; }
.icon-btn.danger { color: var(--paprika); }

.form-grid { display: grid; grid-template-columns: 1fr 1fr; gap: 14px; }
.field { display: flex; flex-direction: column; gap: 4px; font-size: 0.8rem; font-weight: 600; color: var(--crust-soft); }
.span-2 { grid-column: span 2; }
.form-actions { display: flex; justify-content: flex-end; gap: 10px; margin-top: 6px; }
.error-msg { background: var(--paprika-soft); color: var(--paprika); padding: 8px; border-radius: var(--radius-sm); font-size: 0.8rem; }
</style>
