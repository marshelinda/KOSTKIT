<template>
  <main class="auth-page">
    <section class="auth-container">
      <div class="auth-image">
        <div class="auth-image-content">
          <p class="eyebrow">WELCOME TO KOSTKIT</p>
          <h1>Make Your Space Feel Like Home.</h1>
          <p>
            Everything you need to make your boarding life
            more comfortable, practical, and sustainable.
          </p>
        </div>
      </div>

      <div class="auth-form-container">
        <div class="auth-form">
          <RouterLink to="/" class="auth-logo">
            KOST<span>KIT.</span>
          </RouterLink>

          <p class="eyebrow">WELCOME BACK</p>
          <h2>Login to your account</h2>
          <p class="auth-subtitle">
            Enter your details to access your account.
          </p>

          <form @submit.prevent="handleLogin">
            <div class="auth-field">
              <label for="email">Email Address</label>
              <input
                id="email"
                v-model="email"
                type="email"
                placeholder="Enter your email"
                required
              />
            </div>

            <div class="auth-field">
              <label for="password">Password</label>
              <input
                id="password"
                v-model="password"
                type="password"
                placeholder="Enter your password"
                required
              />
            </div>

            <p
              v-if="errorMessage"
              style="color: #b3261e; font-size: 14px; margin-bottom: 12px"
            >
              {{ errorMessage }}
            </p>

            <button type="submit" class="auth-submit-btn" :disabled="loading">
              {{ loading ? 'Loading...' : 'Login' }}
            </button>
          </form>

          <p class="auth-switch">
            Don't have an account?
            <RouterLink to="/register">Create an account</RouterLink>
          </p>

          <RouterLink to="/" class="back-home">
            ← Back to Home
          </RouterLink>
        </div>
      </div>
    </section>
  </main>
</template>

<script setup>
import { ref } from 'vue'
import { useRouter, useRoute } from 'vue-router'
import { useAuthStore } from '../stores/auth'

const router = useRouter()
const route = useRoute()
const authStore = useAuthStore()

const email = ref('')
const password = ref('')
const errorMessage = ref('')
const loading = ref(false)

async function handleLogin() {
  errorMessage.value = ''
  loading.value = true

  try {
    const user = await authStore.login(email.value, password.value)

    if (user.role === 'admin') {
      router.push('/admin')
    } else {
      router.push(route.query.redirect || '/')
    }
  } catch (error) {
    errorMessage.value = error.message
  } finally {
    loading.value = false
  }
}
</script>