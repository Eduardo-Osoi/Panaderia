import { defineStore } from 'pinia'
import { ref } from 'vue'
import { api } from '@/api/client'
import type { Staff } from '@/api/types'

export const useAuthStore = defineStore('auth', () => {
  const token = ref<string | null>(localStorage.getItem('horno_token'))
  const staff = ref<Staff | null>(
    localStorage.getItem('horno_staff') ? JSON.parse(localStorage.getItem('horno_staff')!) : null,
  )
  const loading = ref(false)
  const error = ref<string | null>(null)

  async function login(email: string, password: string) {
    loading.value = true
    error.value = null
    try {
      const { data } = await api.post('/auth/login', { email, password })
      token.value = data.access_token
      staff.value = data.staff
      localStorage.setItem('horno_token', data.access_token)
      localStorage.setItem('horno_staff', JSON.stringify(data.staff))
      return true
    } catch (e: any) {
      error.value = e.response?.data?.detail || 'No se pudo iniciar sesión'
      return false
    } finally {
      loading.value = false
    }
  }

  function logout() {
    token.value = null
    staff.value = null
    localStorage.removeItem('horno_token')
    localStorage.removeItem('horno_staff')
  }

  function isAuthenticated() {
    return !!token.value
  }

  return { token, staff, loading, error, login, logout, isAuthenticated }
})
