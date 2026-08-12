<script setup lang="ts">
import { ref, onMounted, reactive } from 'vue'
import { api } from '@/api/client'
import type { Branch } from '@/api/types'
import { useAuthStore } from '@/stores/auth'
import Icon from '@/components/Icon.vue'
import Modal from '@/components/Modal.vue'

const auth = useAuthStore()
const branches = ref<Branch[]>([])
const loading = ref(true)
const showForm = ref(false)
const saving = ref(false)
const saveError = ref('')

const form = reactive({ name: '', address: '', zone: '' })

async function load() {
  loading.value = true
  const { data } = await api.get('/branches')
  branches.value = data
  loading.value = false
}
onMounted(load)

function openCreate() {
  Object.assign(form, { name: '', address: '', zone: '' })
  saveError.value = ''
  showForm.value = true
}

async function save() {
  saving.value = true
  saveError.value = ''
  try {
    await api.post('/branches', form)
    showForm.value = false
    await load()
  } catch (e: any) {
    saveError.value = e.response?.data?.detail || 'No se pudo guardar la sucursal'
  } finally {
    saving.value = false
  }
}

async function remove(b: Branch) {
  if (!confirm(`¿Eliminar la sucursal "${b.name}"?`)) return
  await api.delete(`/branches/${b.id}`)
  await load()
}
</script>

<template>
  <div>
    <header class="page-header">
      <div>
        <h1>Sucursales</h1>
        <p class="page-sub">Puntos de venta y zonas de operación.</p>
      </div>
      <button v-if="auth.staff?.role === 'admin'" class="btn btn-primary" @click="openCreate">
        <Icon name="plus" :size="16" /> Nueva sucursal
      </button>
    </header>

    <div v-if="loading" class="loading-state">Cargando sucursales…</div>

    <div v-else class="branch-grid">
      <div v-for="b in branches" :key="b.id" class="card branch-card">
        <div class="branch-icon"><Icon name="building" :size="20" /></div>
        <div class="branch-name">{{ b.name }}</div>
        <div class="branch-addr">{{ b.address || 'Sin dirección registrada' }}</div>
        <div class="badge badge-neutral">{{ b.zone || 'Sin zona' }}</div>
        <button
          v-if="auth.staff?.role === 'admin'"
          class="btn btn-ghost icon-btn danger remove-btn"
          @click="remove(b)"
        >
          <Icon name="trash" :size="14" />
        </button>
      </div>
    </div>

    <Modal v-if="showForm" title="Nueva sucursal" @close="showForm = false">
      <form class="form-grid" @submit.prevent="save">
        <label class="field">
          <span>Nombre</span>
          <input v-model="form.name" class="input" required />
        </label>
        <label class="field">
          <span>Dirección</span>
          <input v-model="form.address" class="input" />
        </label>
        <label class="field">
          <span>Zona</span>
          <input v-model="form.zone" class="input" />
        </label>

        <p v-if="saveError" class="error-msg">{{ saveError }}</p>

        <div class="form-actions">
          <button type="button" class="btn btn-secondary" @click="showForm = false">Cancelar</button>
          <button type="submit" class="btn btn-primary" :disabled="saving">
            {{ saving ? 'Guardando…' : 'Guardar sucursal' }}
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
.loading-state { color: var(--trigo); padding: 40px 0; }

.branch-grid { display: grid; grid-template-columns: repeat(auto-fill, minmax(230px, 1fr)); gap: 14px; }
.branch-card { padding: 20px; position: relative; }
.branch-icon {
  width: 40px; height: 40px; border-radius: 10px; background: var(--ember-soft); color: var(--ember-dark);
  display: flex; align-items: center; justify-content: center; margin-bottom: 12px;
}
.branch-name { font-weight: 700; font-family: var(--font-display); font-size: 1.1rem; }
.branch-addr { font-size: 0.8rem; color: var(--trigo); margin: 6px 0 10px; }
.remove-btn { position: absolute; top: 14px; right: 14px; padding: 5px; color: var(--paprika); }

.form-grid { display: flex; flex-direction: column; gap: 14px; }
.field { display: flex; flex-direction: column; gap: 4px; font-size: 0.8rem; font-weight: 600; color: var(--crust-soft); }
.form-actions { display: flex; justify-content: flex-end; gap: 10px; }
.error-msg { background: var(--paprika-soft); color: var(--paprika); padding: 8px; border-radius: var(--radius-sm); font-size: 0.8rem; }
</style>
