<template>
  <main class="auth-page">
    <section class="auth-container">
      <div class="auth-image">
        <div class="auth-image-content">
          <p class="eyebrow">JOIN KOSTKIT</p>
          <h1>Build a Space That Feels Like You.</h1>
          <p>
            Find everything you need for a more comfortable,
            practical, and sustainable boarding life.
          </p>
        </div>
      </div>

      <div class="auth-form-container">
        <div class="auth-form">
          <RouterLink to="/" class="auth-logo">
            KOST<span>KIT.</span>
          </RouterLink>

          <p class="eyebrow">GET STARTED</p>
          <h2>Create an account</h2>
          <p class="auth-subtitle">
            Join KOSTKIT and make your boarding life easier.
          </p>

          <form @submit.prevent="handleRegister">
            <div class="auth-field">
              <label for="name">Full Name</label>
              <input id="name" v-model="name" type="text"
                placeholder="Enter your full name" required />
            </div>

            <div class="auth-field">
              <label for="email">Email Address</label>
              <input id="email" v-model="email" type="email"
                placeholder="Enter your email" required />
            </div>

            <div class="auth-field">
              <label for="password">Password</label>
              <input id="password" v-model="password" type="password"
                placeholder="Create a password" minlength="8" required />
            </div>

            <div class="auth-field">
              <label for="confirmPassword">Confirm Password</label>
              <input id="confirmPassword" v-model="confirmPassword"
                type="password" placeholder="Confirm your password" required />
            </div>

            <p
              v-if="errorMessage"
              style="color: #b3261e; font-size: 14px; margin-bottom: 12px"
            >
              {{ errorMessage }}
            </p>

            <button type="submit" class="auth-submit-btn" :disabled="loading">
              {{ loading ? 'Loading...' : 'Create Account' }}
            </button>
          </form>

          <p class="auth-switch">
            Already have an account?
            <RouterLink to="/login">Login</RouterLink>
          </p>

          <RouterLink to="/" class="back-home">← Back to Home</RouterLink>
        </div>
      </div>
    </section>
  </main>
</template>

<script setup>
import { ref } from 'vue'
import { RouterLink, useRouter } from 'vue-router'
import { useAuthStore } from '../stores/auth'

const router = useRouter()
const authStore = useAuthStore()

const name = ref('')
const email = ref('')
const password = ref('')
const confirmPassword = ref('')
const errorMessage = ref('')
const loading = ref(false)

async function handleRegister() {
  errorMessage.value = ''

  if (password.value !== confirmPassword.value) {
    errorMessage.value = 'Password dan konfirmasi password tidak sama.'
    return
  }

  loading.value = true

  try {
    await authStore.register(name.value, email.value, password.value)
    router.push('/')
  } catch (error) {
    errorMessage.value = error.message
  } finally {
    loading.value = false
  }
}
</script>