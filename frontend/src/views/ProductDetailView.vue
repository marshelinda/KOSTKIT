<template>
  <main v-if="loading" class="not-found">
    <h2>Loading...</h2>
  </main>

  <main class="detail-page" v-else-if="product">
    <div class="breadcrumb">
      <RouterLink to="/">Home</RouterLink> /
      <RouterLink to="/products">Products</RouterLink> /
      {{ product.name }}
    </div>

    <section class="detail-container">
      <div class="detail-image">
        <img :src="product.image" :alt="product.name" />
      </div>

      <div class="detail-info">
        <span class="product-tag">{{ product.condition }}</span>

        <p class="detail-category">{{ product.category }}</p>

        <h1>{{ product.name }}</h1>

        <h2>
          Rp{{ product.price.toLocaleString('id-ID') }}
        </h2>

        <p class="detail-description">
          {{ product.description }}
        </p>

        <p class="stock-info">
          Stock: {{ product.stock }} items available
        </p>

        <div class="quantity-control">
          <label>Quantity</label>
          <div class="quantity-buttons">
            <button @click="quantity > 1 && quantity--">−</button>
            <span>{{ quantity }}</span>
            <button @click="quantity < product.stock && quantity++">+</button>
          </div>
        </div>

        <button
          class="detail-cart-btn"
          :disabled="product.stock < 1"
          @click="addToCart"
        >
          {{ product.stock < 1 ? 'Out of Stock' : 'Add to Cart' }}
        </button>

        <p v-if="message" class="success-message">
          {{ message }}
        </p>
      </div>
    </section>
  </main>

  <main v-else class="not-found">
    <h2>Product not found</h2>
    <RouterLink to="/products">Back to Products</RouterLink>
  </main>
</template>

<script setup>
import { ref, watch } from 'vue'
import { useRoute, RouterLink } from 'vue-router'
import { useCartStore } from '../stores/cart'
import { api } from '../api'

const cartStore = useCartStore()
const route = useRoute()

const quantity = ref(1)
const message = ref('')
const product = ref(null)
const loading = ref(true)

async function loadProduct() {
  loading.value = true
  message.value = ''
  quantity.value = 1

  try {
    product.value = await api.getProduct(route.params.id)
  } catch (error) {
    product.value = null
  } finally {
    loading.value = false
  }
}

watch(() => route.params.id, loadProduct, { immediate: true })

function addToCart() {
  const success = cartStore.addItem(product.value, quantity.value)

  if (success) {
    message.value = 'Product successfully added to cart!'
  } else {
    message.value = 'Quantity exceeds available stock.'
  }
}
</script>