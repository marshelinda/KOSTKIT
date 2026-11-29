
<template>
  <main class="catalog-page">
    <section class="catalog-header">
      <p class="eyebrow">KOSTKIT COLLECTION</p>
      <h1>Find Your Essentials</h1>
      <p>Everything you need to make your boarding life easier.</p>
    </section>

    <section class="catalog-content">
      <div class="catalog-toolbar">
        <input
          v-model="search"
          type="text"
          placeholder="Search your essentials..."
          class="search-input"
        />

        <select v-model="selectedCategory" class="filter-select">
          <option value="All">All Categories</option>
          <option value="Room Essentials">Room Essentials</option>
          <option value="Kitchen & Dining">Kitchen & Dining</option>
          <option value="Cleaning Supplies">Cleaning Supplies</option>
          <option value="Storage & Organizer">Storage & Organizer</option>
        </select>

        <select v-model="selectedCondition" class="filter-select">
          <option value="All">All Conditions</option>
          <option value="New">New</option>
          <option value="Pre-loved">Pre-loved</option>
        </select>
      </div>

      <p class="result-count">
        Showing {{ filteredProducts.length }} products
      </p>

      <div class="catalog-grid">
        <article
          v-for="product in filteredProducts"
          :key="product.id"
          class="catalog-card"
        >
          <img :src="product.image" :alt="product.name" />

          <div class="catalog-card-info">
            <div class="product-labels">
              <span class="product-tag">{{ product.condition }}</span>
              <span class="category-label">{{ product.category }}</span>
            </div>

            <h3>{{ product.name }}</h3>
            <p class="catalog-price">
              Rp{{ product.price.toLocaleString('id-ID') }}
            </p>

            <RouterLink
            :to="`/products/${product.id}`"
            class="add-cart-btn"
            >
            View Product
            </RouterLink>
          </div>
        </article>
      </div>

      <p v-if="filteredProducts.length === 0" class="empty-result">
        No products found. Try another search.
      </p>
    </section>
  </main>
</template>

<script setup>
import { ref, computed } from 'vue'
import { RouterLink } from 'vue-router'

const search = ref('')
const selectedCategory = ref('All')
const selectedCondition = ref('All')

const products = ref([
  {
    id: 1,
    name: 'Storage Organizer',
    category: 'Storage & Organizer',
    condition: 'New',
    price: 85000,
    image: 'https://images.unsplash.com/photo-1598300056393-4aac492f4344?w=600'
  },
  {
    id: 2,
    name: 'Minimalist Desk Lamp',
    category: 'Room Essentials',
    condition: 'Pre-loved',
    price: 55000,
    image: 'https://images.unsplash.com/photo-1507473885765-e6ed057f782c?w=600'
  },
  {
    id: 3,
    name: 'Kitchen Utensils Set',
    category: 'Kitchen & Dining',
    condition: 'New',
    price: 75000,
    image: 'https://images.unsplash.com/photo-1556911220-bff31c812dba?w=600'
  },
  {
    id: 4,
    name: 'Cleaning Brush Set',
    category: 'Cleaning Supplies',
    condition: 'New',
    price: 35000,
    image: 'https://images.unsplash.com/photo-1581578731548-c64695cc6952?w=600'
  },
  {
    id: 5,
    name: 'Foldable Storage Shelf',
    category: 'Storage & Organizer',
    condition: 'Pre-loved',
    price: 65000,
    image: 'https://images.unsplash.com/photo-1595428774223-ef52624120d2?w=600'
  },
  {
    id: 6,
    name: 'Dining Plate Set',
    category: 'Kitchen & Dining',
    condition: 'New',
    price: 45000,
    image: 'https://images.unsplash.com/photo-1603199506016-b9a594b593c0?w=600'
  }
])

const filteredProducts = computed(() => {
  return products.value.filter(product => {
    const matchesSearch = product.name
      .toLowerCase()
      .includes(search.value.toLowerCase())

    const matchesCategory =
      selectedCategory.value === 'All' ||
      product.category === selectedCategory.value

    const matchesCondition =
      selectedCondition.value === 'All' ||
      product.condition === selectedCondition.value

    return matchesSearch && matchesCategory && matchesCondition
  })
})
</script>
