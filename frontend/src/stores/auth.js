import { defineStore } from 'pinia'
import { ref, computed } from 'vue'
import { api } from '../api'

export const useAuthStore = defineStore('auth', () => {
  const user = ref(
    JSON.parse(localStorage.getItem('kostkit-user')) || null
  )
  const token = ref(localStorage.getItem('token'))

  const isAuthenticated = computed(() => !!user.value && !!token.value)
  const isAdmin = computed(() => user.value?.role === 'admin')

  async function login(email, password) {
    if (!email || !password) {
      throw new Error('Email dan password wajib diisi.')
    }

    const data = await api.login(email, password)
    token.value = data.access_token

    const me = await api.me()
    user.value = {
      id: me.id,
      name: me.name,
      email: me.email,
      role: me.role
    }
    localStorage.setItem('kostkit-user', JSON.stringify(user.value))

    return user.value
  }

  async function register(name, email, password) {
    if (!name || !email || !password) {
      throw new Error('Semua data wajib diisi.')
    }

    await api.register({ name, email, password })
    return login(email, password)
  }

  function logout() {
    user.value = null
    token.value = null
    localStorage.removeItem('kostkit-user')
    localStorage.removeItem('token')
  }

  return {
    user,
    token,
    isAuthenticated,
    isAdmin,
    login,
    register,
    logout
  }
})