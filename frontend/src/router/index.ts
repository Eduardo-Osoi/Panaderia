import { createRouter, createWebHistory } from 'vue-router'
import { useAuthStore } from '@/stores/auth'

const router = createRouter({
  history: createWebHistory(),
  routes: [
    { path: '/login', name: 'login', component: () => import('@/views/LoginView.vue'), meta: { public: true } },
    {
      path: '/',
      component: () => import('@/views/AppShell.vue'),
      children: [
        { path: '', name: 'dashboard', component: () => import('@/views/DashboardView.vue') },
        { path: 'pedidos', name: 'orders', component: () => import('@/views/OrdersView.vue') },
        { path: 'inventario', name: 'inventory', component: () => import('@/views/InventoryView.vue') },
        { path: 'clientes', name: 'customers', component: () => import('@/views/CustomersView.vue') },
        { path: 'personal', name: 'staff', component: () => import('@/views/StaffView.vue') },
        { path: 'sucursales', name: 'branches', component: () => import('@/views/BranchesView.vue') },
      ],
    },
    { path: '/:pathMatch(.*)*', redirect: '/' },
  ],
})

router.beforeEach((to) => {
  const auth = useAuthStore()
  if (!to.meta.public && !auth.isAuthenticated()) {
    return { name: 'login' }
  }
  if (to.name === 'login' && auth.isAuthenticated()) {
    return { name: 'dashboard' }
  }
})

export default router
