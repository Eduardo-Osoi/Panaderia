<script setup lang="ts">
import { useAuthStore } from '@/stores/auth'
import { useRouter } from 'vue-router'
import Icon from '@/components/Icon.vue'

const auth = useAuthStore()
const router = useRouter()

const nav = [
  { name: 'dashboard', label: 'Panel', icon: 'dashboard' },
  { name: 'orders', label: 'Pedidos', icon: 'orders' },
  { name: 'inventory', label: 'Inventario', icon: 'inventory' },
  { name: 'customers', label: 'Clientes', icon: 'customers' },
  { name: 'staff', label: 'Personal', icon: 'staff' },
  { name: 'branches', label: 'Sucursales', icon: 'branches' },
]

function logout() {
  auth.logout()
  router.push({ name: 'login' })
}

const roleLabels: Record<string, string> = {
  admin: 'Administrador',
  encargado: 'Encargado',
  cajero: 'Cajero',
  panadero: 'Panadero',
}
</script>

<template>
  <div class="shell">
    <aside class="sidebar">
      <div class="sidebar-brand">
        <div class="brand-icon">
          <Icon name="wheat" :size="20" />
        </div>
        <span>HORNO</span>
      </div>

      <nav class="sidebar-nav">
        <router-link
          v-for="item in nav"
          :key="item.name"
          :to="{ name: item.name }"
          class="nav-item"
          active-class="nav-item-active"
        >
          <Icon :name="item.icon" :size="18" />
          <span>{{ item.label }}</span>
        </router-link>
      </nav>

      <div class="sidebar-footer">
        <div class="staff-card">
          <div class="staff-avatar">{{ auth.staff?.name?.[0] || '?' }}</div>
          <div class="staff-info">
            <div class="staff-name">{{ auth.staff?.name }}</div>
            <div class="staff-role">{{ roleLabels[auth.staff?.role || ''] || auth.staff?.role }}</div>
          </div>
        </div>
        <button class="btn btn-ghost logout-btn" @click="logout">
          <Icon name="logout" :size="16" />
          Cerrar sesión
        </button>
      </div>
    </aside>

    <main class="content">
      <router-view v-slot="{ Component }">
        <transition name="fade" mode="out-in">
          <component :is="Component" />
        </transition>
      </router-view>
    </main>
  </div>
</template>

<style scoped>
.shell {
  display: grid;
  grid-template-columns: 240px 1fr;
  min-height: 100vh;
}
@media (max-width: 860px) {
  .shell { grid-template-columns: 76px 1fr; }
  .sidebar-brand span, .nav-item span, .staff-info, .logout-btn span { display: none; }
  .sidebar-nav .nav-item { justify-content: center; }
}

.sidebar {
  background: var(--crust);
  color: var(--masa);
  display: flex;
  flex-direction: column;
  padding: 22px 14px;
  position: sticky;
  top: 0;
  height: 100vh;
}

.sidebar-brand {
  display: flex;
  align-items: center;
  gap: 10px;
  padding: 6px 10px 26px;
  font-family: var(--font-display);
  font-weight: 800;
  font-size: 1.15rem;
  letter-spacing: 0.1em;
  color: var(--miel-soft);
}
.brand-icon {
  width: 34px;
  height: 34px;
  border-radius: 10px;
  background: var(--ember);
  color: var(--masa);
  display: flex;
  align-items: center;
  justify-content: center;
  flex-shrink: 0;
}

.sidebar-nav { display: flex; flex-direction: column; gap: 3px; flex: 1; }
.nav-item {
  display: flex;
  align-items: center;
  gap: 12px;
  padding: 11px 14px;
  border-radius: var(--radius-sm);
  text-decoration: none;
  color: #d8c3ac;
  font-size: 0.9rem;
  font-weight: 600;
  transition: background 0.12s ease, color 0.12s ease;
}
.nav-item:hover { background: rgba(255, 255, 255, 0.06); color: var(--masa); }
.nav-item-active {
  background: var(--ember);
  color: var(--white);
}

.sidebar-footer {
  border-top: 1px solid rgba(255, 255, 255, 0.1);
  padding-top: 14px;
  display: flex;
  flex-direction: column;
  gap: 10px;
}
.staff-card { display: flex; align-items: center; gap: 10px; padding: 4px 8px; }
.staff-avatar {
  width: 34px;
  height: 34px;
  border-radius: 50%;
  background: var(--miel);
  color: var(--crust);
  display: flex;
  align-items: center;
  justify-content: center;
  font-weight: 800;
  font-family: var(--font-display);
  flex-shrink: 0;
}
.staff-name { font-size: 0.85rem; font-weight: 700; color: var(--masa); }
.staff-role { font-size: 0.72rem; color: #b89b7c; }
.logout-btn { justify-content: flex-start; color: #d8c3ac; }
.logout-btn:hover { background: rgba(255, 255, 255, 0.08); color: var(--masa); }

.content {
  padding: 32px 40px;
  max-width: 1400px;
  width: 100%;
}
@media (max-width: 640px) {
  .content { padding: 20px; }
}
</style>
