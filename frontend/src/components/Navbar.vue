
<template>
  <nav class="navbar">
    <div class="nav-container">
      <RouterLink to="/" class="logo">
        KOST<span>KIT.</span>
      </RouterLink>

      <div class="nav-links">
        <RouterLink to="/">Home</RouterLink>
        <RouterLink to="/products">Products</RouterLink>
        <RouterLink to="/orders">My Orders</RouterLink>
        <a href="#">Rental</a>
        <a href="#">Trade-in</a>
      </div>

      <div class="nav-actions">
        <RouterLink to="/cart">
            Cart
        </RouterLink>

        <a href="#">Login</a>
        <a href="#" class="signup-btn">Sign Up</a>
      </div>
    </div>
  </nav>
</template>

<script setup>
import { RouterLink } from 'vue-router'
</script>
