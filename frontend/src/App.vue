<template>
  <!-- Customer Navbar -->
  <Navbar
    v-if="
      !['login', 'register'].includes(route.name) &&
      !route.path.startsWith('/admin')
    "
  />

  <RouterView />
</template>

<script setup>
// Vue Router
import { RouterView, useRoute } from 'vue-router'

// Components
import Navbar from './components/Navbar.vue'

const route = useRoute()
</script>