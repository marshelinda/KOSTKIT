<template>
  <nav class="navbar">
    <div class="nav-container">

      <!-- LOGO -->
      <RouterLink to="/" class="logo">
        KOST<span>KIT.</span>
      </RouterLink>

      <!-- CUSTOMER NAVIGATION -->
      <div class="nav-links">
        <RouterLink to="/">Home</RouterLink>
        <RouterLink to="/products">Products</RouterLink>
        <RouterLink to="/trade-in">Trade-In</RouterLink>
        <RouterLink to="/rental">Rental</RouterLink>

        <RouterLink
          v-if="isCustomer"
          to="/orders"
        >
          My Orders
        </RouterLink>
      </div>

      <!-- NAVIGATION ACTIONS -->
      <div class="nav-actions">

        <!-- Guest -->
        <template v-if="!authStore.isAuthenticated">
          <RouterLink to="/login" class="login-link">
            Login
          </RouterLink>

          <RouterLink to="/register" class="signup-btn">
            Sign Up
          </RouterLink>
        </template>

        <!-- Admin -->
        <template v-else-if="isAdmin">
          <RouterLink to="/admin" class="login-link">
            Dashboard
          </RouterLink>

          <button
            class="logout-btn"
            @click="handleLogout"
          >
            <span>↪</span>
            Logout
          </button>
        </template>

        <!-- Customer -->
        <template v-else-if="isCustomer">
          <RouterLink to="/cart" class="cart-link">
            Cart
          </RouterLink>

          <span class="user-greeting">
            Hi, {{ authStore.user.name }}
          </span>

          <button
            class="logout-btn"
            @click="handleLogout"
          >
            <span>↪</span>
            Logout
          </button>
        </template>

      </div>
    </div>
  </nav>
</template>

<script setup>
// Vue
import { computed } from 'vue'

// Vue Router
import { useRouter, RouterLink } from 'vue-router'

// Authentication Store
import { useAuthStore } from '../stores/auth'

const router = useRouter()
const authStore = useAuthStore()

// Check customer role
const isCustomer = computed(() => {
  return authStore.isAuthenticated &&
    authStore.user?.role === 'customer'
})

// Check admin role
const isAdmin = computed(() => {
  return authStore.isAuthenticated &&
    authStore.user?.role === 'admin'
})

// Logout
function handleLogout() {
  authStore.logout()
  router.push('/')
}
</script>