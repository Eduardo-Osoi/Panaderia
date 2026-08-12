<script setup lang="ts">
import { ref, onMounted, reactive, computed } from 'vue'
import { api } from '@/api/client'
import type { Customer } from '@/api/types'
import Icon from '@/components/Icon.vue'
import Modal from '@/components/Modal.vue'

const customers = ref<Customer[]>([])
const loading = ref(true)
const search = ref('')
const showForm = ref(false)
const editing = ref<Customer | null>(null)
const saving = ref(false)
const saveError = ref('')

const emptyForm = () => ({ name: '', email: '', phone: '', notes: '' })
const form = reactive(emptyForm())

async function load() {
  loading.value = true
  const { data } = await api.get('/customers')
  customers.value = data
  loading.value = false
}
onMounted(load)

const filtered = computed(() =>
  customers.value.filter((c) => c.name.toLowerCase().includes(search.value.toLowerCase())),
)

function openCreate() {
  editing.value = null
  Object.assign(form, emptyForm())
  saveError.value = ''
  showForm.value = true
}
function openEdit(c: Customer) {
  editing.value = c
  Object.assign(form, c)
  saveError.value = ''
  showForm.value = true
}

async function save() {
  saving.value = true
  saveError.value = ''
  try {
    if (editing.value) await api.put(`/customers/${editing.value.id}`, form)
    else await api.post('/customers', form)
    showForm.value = false
    await load()
  } catch (e: any) {
    saveError.value = e.response?.data?.detail || 'No se pudo guardar el cliente'
  } finally {
    saving.value = false
  }
}

async function remove(c: Customer) {
  if (!confirm(`¿Eliminar a "${c.name}" de clientes?`)) return
  await api.delete(`/customers/${c.id}`)
  await load()
}
</script>

<template>
  <div>
    <header class="page-header">
      <div>
        <h1>Clientes</h1>
        <p class="page-sub">Tu cartera de clientes frecuentes y puntos de lealtad.</p>
      </div>
      <button class="btn btn-primary" @click="openCreate">
        <Icon name="plus" :size="16" /> Nuevo cliente
      </button>
    </header>

    <div class="toolbar">
      <div class="search-box">
        <Icon name="search" :size="16" />
        <input v-model="search" class="input search-input" placeholder="Buscar cliente…" />
      </div>
    </div>

    <div v-if="loading" class="loading-state">Cargando clientes…</div>

    <div v-else class="customer-grid">
      <div v-for="c in filtered" :key="c.id" class="card customer-card">
        <div class="customer-avatar">{{ c.name[0] }}</div>
        <div class="customer-info">
          <div class="customer-name">{{ c.name }}</div>
          <div class="customer-meta">{{ c.email || 'Sin correo' }}</div>
          <div class="customer-meta">{{ c.phone || 'Sin teléfono' }}</div>
        </div>
        <div class="customer-points badge badge-miel">{{ c.loyalty_points }} pts</div>
        <div class="customer-actions">
          <button class="btn btn-ghost icon-btn" @click="openEdit(c)"><Icon name="edit" :size="14" /></button>
          <button class="btn btn-ghost icon-btn danger" @click="remove(c)"><Icon name="trash" :size="14" /></button>
        </div>
      </div>
    </div>

    <Modal v-if="showForm" :title="editing ? 'Editar cliente' : 'Nuevo cliente'" @close="showForm = false">
      <form class="form-grid" @submit.prevent="save">
        <label class="field">
          <span>Nombre</span>
          <input v-model="form.name" class="input" required />
        </label>
        <label class="field">
          <span>Correo</span>
          <input v-model="form.email" type="email" class="input" />
        </label>
        <label class="field">
          <span>Teléfono</span>
          <input v-model="form.phone" class="input" />
        </label>
        <label class="field">
          <span>Notas</span>
          <textarea v-model="form.notes" class="input" rows="3" />
        </label>

        <p v-if="saveError" class="error-msg">{{ saveError }}</p>

        <div class="form-actions">
          <button type="button" class="btn btn-secondary" @click="showForm = false">Cancelar</button>
          <button type="submit" class="btn btn-primary" :disabled="saving">
            {{ saving ? 'Guardando…' : 'Guardar cliente' }}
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
  max-width: 320px; display: flex; align-items: center; gap: 8px;
  background: var(--white); border: 1.5px solid var(--masa-line);
  border-radius: var(--radius-sm); padding: 0 12px; color: var(--trigo);
}
.search-input { border: none; padding: 10px 0; }
.search-input:focus { outline: none; }

.loading-state { color: var(--trigo); padding: 40px 0; }

.customer-grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(260px, 1fr));
  gap: 14px;
}
.customer-card {
  padding: 18px;
  display: grid;
  grid-template-columns: auto 1fr auto;
  grid-template-rows: auto auto;
  gap: 10px 12px;
  align-items: center;
}
.customer-avatar {
  width: 42px; height: 42px; border-radius: 50%;
  background: var(--miel-soft); color: #8A5A16;
  display: flex; align-items: center; justify-content: center;
  font-weight: 800; font-family: var(--font-display);
  grid-row: span 2;
}
.customer-name { font-weight: 700; }
.customer-meta { font-size: 0.78rem; color: var(--trigo); }
.customer-points { grid-row: 1; justify-self: end; }
.customer-actions { grid-column: 1 / -1; display: flex; justify-content: flex-end; gap: 4px; border-top: 1px solid var(--masa-line); padding-top: 8px; }
.icon-btn { padding: 5px; }
.icon-btn.danger { color: var(--paprika); }

.form-grid { display: flex; flex-direction: column; gap: 14px; }
.field { display: flex; flex-direction: column; gap: 4px; font-size: 0.8rem; font-weight: 600; color: var(--crust-soft); }
.form-actions { display: flex; justify-content: flex-end; gap: 10px; }
.error-msg { background: var(--paprika-soft); color: var(--paprika); padding: 8px; border-radius: var(--radius-sm); font-size: 0.8rem; }
textarea.input { font-family: var(--font-body); resize: vertical; }
</style>
