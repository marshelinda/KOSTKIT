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
          <option
            v-for="category in categories"
            :key="category.id"
            :value="category.name"
          >
            {{ category.name }}
          </option>
        </select>

        <select v-model="selectedCondition" class="filter-select">
          <option value="All">All Conditions</option>
          <option value="New">New</option>
          <option value="Pre-loved">Pre-loved</option>
        </select>
      </div>

      <p v-if="loading" class="result-count">Loading products...</p>
      <p v-else-if="errorMessage" class="empty-result">{{ errorMessage }}</p>

      <template v-else>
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
      </template>
    </section>
  </main>
</template>

<script setup>
import { ref, computed, onMounted } from 'vue'
import { RouterLink } from 'vue-router'
import { api } from '../api'

const search = ref('')
const selectedCategory = ref('All')
const selectedCondition = ref('All')

const products = ref([])
const categories = ref([])
const loading = ref(true)
const errorMessage = ref('')

onMounted(async () => {
  try {
    const [productList, categoryList] = await Promise.all([
      api.getProducts(),
      api.getCategories()
    ])
    products.value = productList
    categories.value = categoryList
  } catch (error) {
    errorMessage.value = 'Gagal memuat produk. Pastikan backend berjalan.'
  } finally {
    loading.value = false
  }
})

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