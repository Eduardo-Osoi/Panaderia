<script setup lang="ts">
import { ref, onMounted, reactive, computed } from 'vue'
import { api } from '@/api/client'
import type { Staff, Branch } from '@/api/types'
import { useAuthStore } from '@/stores/auth'
import Icon from '@/components/Icon.vue'
import Modal from '@/components/Modal.vue'

const auth = useAuthStore()
const staffList = ref<Staff[]>([])
const branches = ref<Branch[]>([])
const loading = ref(true)
const showForm = ref(false)
const editing = ref<Staff | null>(null)
const saving = ref(false)
const saveError = ref('')

const emptyForm = () => ({
  name: '', email: '', phone: '', role: 'cajero', branch_id: '' as number | '', active: true, password: '',
})
const form = reactive(emptyForm())

async function load() {
  loading.value = true
  const [s, b] = await Promise.all([api.get('/staff'), api.get('/branches')])
  staffList.value = s.data
  branches.value = b.data
  loading.value = false
}
onMounted(load)

const isAdmin = computed(() => auth.staff?.role === 'admin')

const roleLabels: Record<string, string> = {
  admin: 'Administrador', encargado: 'Encargado', cajero: 'Cajero', panadero: 'Panadero',
}

function openCreate() {
  editing.value = null
  Object.assign(form, emptyForm())
  saveError.value = ''
  showForm.value = true
}
function openEdit(s: Staff) {
  editing.value = s
  Object.assign(form, { ...s, branch_id: s.branch_id || '', password: '' })
  saveError.value = ''
  showForm.value = true
}

async function save() {
  saving.value = true
  saveError.value = ''
  try {
    const payload: any = { ...form, branch_id: form.branch_id || null }
    if (editing.value) {
      if (!payload.password) delete payload.password
      await api.put(`/staff/${editing.value.id}`, payload)
    } else {
      await api.post('/staff', payload)
    }
    showForm.value = false
    await load()
  } catch (e: any) {
    saveError.value = e.response?.data?.detail || 'No se pudo guardar el empleado'
  } finally {
    saving.value = false
  }
}

async function remove(s: Staff) {
  if (!confirm(`¿Eliminar a "${s.name}" del personal?`)) return
  await api.delete(`/staff/${s.id}`)
  await load()
}
</script>

<template>
  <div>
    <header class="page-header">
      <div>
        <h1>Personal</h1>
        <p class="page-sub">Administradores, encargados, cajeros y panaderos.</p>
      </div>
      <button v-if="isAdmin" class="btn btn-primary" @click="openCreate">
        <Icon name="plus" :size="16" /> Nuevo empleado
      </button>
    </header>

    <div v-if="loading" class="loading-state">Cargando personal…</div>

    <div v-else class="card table-wrap">
      <table>
        <thead>
          <tr>
            <th>Nombre</th>
            <th>Rol</th>
            <th>Sucursal</th>
            <th>Contacto</th>
            <th>Estado</th>
            <th v-if="isAdmin"></th>
          </tr>
        </thead>
        <tbody>
          <tr v-for="s in staffList" :key="s.id">
            <td>
              <div class="staff-name-cell">
                <div class="mini-avatar">{{ s.name[0] }}</div>
                {{ s.name }}
              </div>
            </td>
            <td><span class="badge badge-ember">{{ roleLabels[s.role] || s.role }}</span></td>
            <td>{{ s.branch?.name || '—' }}</td>
            <td class="mono">{{ s.email }}</td>
            <td>
              <span class="badge" :class="s.active ? 'badge-menta' : 'badge-paprika'">
                {{ s.active ? 'Activo' : 'Inactivo' }}
              </span>
            </td>
            <td v-if="isAdmin" class="row-actions">
              <button class="btn btn-ghost icon-btn" @click="openEdit(s)"><Icon name="edit" :size="15" /></button>
              <button class="btn btn-ghost icon-btn danger" @click="remove(s)"><Icon name="trash" :size="15" /></button>
            </td>
          </tr>
        </tbody>
      </table>
    </div>

    <Modal v-if="showForm" :title="editing ? 'Editar empleado' : 'Nuevo empleado'" @close="showForm = false">
      <form class="form-grid" @submit.prevent="save">
        <label class="field">
          <span>Nombre</span>
          <input v-model="form.name" class="input" required />
        </label>
        <label class="field">
          <span>Correo</span>
          <input v-model="form.email" type="email" class="input" required :disabled="!!editing" />
        </label>
        <label class="field">
          <span>Teléfono</span>
          <input v-model="form.phone" class="input" />
        </label>
        <label class="field">
          <span>Rol</span>
          <select v-model="form.role" class="input">
            <option value="admin">Administrador</option>
            <option value="encargado">Encargado</option>
            <option value="cajero">Cajero</option>
            <option value="panadero">Panadero</option>
          </select>
        </label>
        <label class="field">
          <span>Sucursal</span>
          <select v-model="form.branch_id" class="input">
            <option value="">Sin asignar</option>
            <option v-for="b in branches" :key="b.id" :value="b.id">{{ b.name }}</option>
          </select>
        </label>
        <label class="field">
          <span>{{ editing ? 'Nueva contraseña (opcional)' : 'Contraseña' }}</span>
          <input v-model="form.password" type="password" class="input" :required="!editing" />
        </label>
        <label class="field checkbox-field">
          <input v-model="form.active" type="checkbox" />
          <span>Cuenta activa</span>
        </label>

        <p v-if="saveError" class="error-msg">{{ saveError }}</p>

        <div class="form-actions">
          <button type="button" class="btn btn-secondary" @click="showForm = false">Cancelar</button>
          <button type="submit" class="btn btn-primary" :disabled="saving">
            {{ saving ? 'Guardando…' : 'Guardar empleado' }}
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
.table-wrap { overflow-x: auto; }

.staff-name-cell { display: flex; align-items: center; gap: 10px; font-weight: 600; }
.mini-avatar {
  width: 28px; height: 28px; border-radius: 50%; background: var(--ember-soft); color: var(--ember-dark);
  display: flex; align-items: center; justify-content: center; font-weight: 800; font-size: 0.78rem;
  font-family: var(--font-display);
}
.row-actions { display: flex; gap: 4px; }
.icon-btn { padding: 6px; }
.icon-btn.danger { color: var(--paprika); }

.form-grid { display: flex; flex-direction: column; gap: 14px; }
.field { display: flex; flex-direction: column; gap: 4px; font-size: 0.8rem; font-weight: 600; color: var(--crust-soft); }
.checkbox-field { flex-direction: row; align-items: center; gap: 8px; }
.form-actions { display: flex; justify-content: flex-end; gap: 10px; }
.error-msg { background: var(--paprika-soft); color: var(--paprika); padding: 8px; border-radius: var(--radius-sm); font-size: 0.8rem; }
</style>
