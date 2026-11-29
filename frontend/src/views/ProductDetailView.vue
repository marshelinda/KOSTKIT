
<template>
  <main class="detail-page" v-if="product">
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

        <button class="detail-cart-btn" @click="addToCart">
          Add to Cart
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
import { ref, computed } from 'vue'
import { useRoute, RouterLink } from 'vue-router'
import { useCartStore } from '../stores/cart'

const cartStore = useCartStore()

const route = useRoute()
const quantity = ref(1)
const message = ref('')

const products = [
  {
    id: 1,
    name: 'Storage Organizer',
    category: 'Storage & Organizer',
    condition: 'New',
    price: 85000,
    stock: 15,
    image: 'https://images.unsplash.com/photo-1598300056393-4aac492f4344?w=600',
    description: 'Organizer praktis untuk menyimpan berbagai perlengkapan kamar kos agar lebih rapi dan teratur.'
  },
  {
    id: 2,
    name: 'Minimalist Desk Lamp',
    category: 'Room Essentials',
    condition: 'Pre-loved',
    price: 55000,
    stock: 3,
    image: 'https://images.unsplash.com/photo-1507473885765-e6ed057f782c?w=600',
    description: 'Lampu meja minimalis untuk membantu aktivitas belajar dan bekerja di kamar kos.'
  },
  {
    id: 3,
    name: 'Kitchen Utensils Set',
    category: 'Kitchen & Dining',
    condition: 'New',
    price: 75000,
    stock: 12,
    image: 'https://images.unsplash.com/photo-1556911220-bff31c812dba?w=600',
    description: 'Peralatan dapur praktis untuk memenuhi kebutuhan memasak sehari-hari.'
  },
  {
    id: 4,
    name: 'Cleaning Brush Set',
    category: 'Cleaning Supplies',
    condition: 'New',
    price: 35000,
    stock: 20,
    image: 'https://images.unsplash.com/photo-1581578731548-c64695cc6952?w=600',
    description: 'Satu set perlengkapan kebersihan untuk menjaga kamar kos tetap bersih.'
  },
  {
    id: 5,
    name: 'Foldable Storage Shelf',
    category: 'Storage & Organizer',
    condition: 'Pre-loved',
    price: 65000,
    stock: 2,
    image: 'https://images.unsplash.com/photo-1595428774223-ef52624120d2?w=600',
    description: 'Rak penyimpanan lipat yang praktis dan hemat ruang untuk kamar kos.'
  },
  {
    id: 6,
    name: 'Dining Plate Set',
    category: 'Kitchen & Dining',
    condition: 'New',
    price: 45000,
    stock: 10,
    image: 'https://images.unsplash.com/photo-1603199506016-b9a594b593c0?w=600',
    description: 'Set perlengkapan makan untuk kebutuhan sehari-hari.'
  }
]

const product = computed(() =>
  products.find(item => item.id === Number(route.params.id))
)

function addToCart() {
  const success = cartStore.addItem(product.value, quantity.value)

  if (success) {
    message.value = 'Product successfully added to cart!'
  } else {
    message.value = 'Quantity exceeds available stock.'
  }
}
</script>
