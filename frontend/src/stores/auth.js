
import { defineStore } from 'pinia'
import { ref, computed } from 'vue'

export const useAuthStore = defineStore('auth', () => {
  const user = ref(
    JSON.parse(localStorage.getItem('kostkit-user')) || null
  )

  const isAuthenticated = computed(() => !!user.value)

  function login(email, password) {
    // Demo admin account
    if (
      email === 'admin@kostkit.com' &&
      password === 'admin123'
    ) {
      user.value = {
        name: 'KOSTKIT Admin',
        email,
        role: 'admin'
      }
    } else {
      // Demo customer login
      if (!email || !password) {
        throw new Error('Email dan password wajib diisi.')
      }

      user.value = {
        name: email.split('@')[0],
        email,
        role: 'customer'
      }
    }

    localStorage.setItem('kostkit-user', JSON.stringify(user.value))

    return user.value
  }

  function register(name, email, password) {
    if (!name || !email || !password) {
      throw new Error('Semua data wajib diisi.')
    }

    user.value = {
      name,
      email,
      role: 'customer'
    }

    localStorage.setItem('kostkit-user', JSON.stringify(user.value))

    return user.value
  }

  function logout() {
    user.value = null
    localStorage.removeItem('kostkit-user')
  }

  return {
    user,
    isAuthenticated,
    login,
    register,
    logout
  }
})
