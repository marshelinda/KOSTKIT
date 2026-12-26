<template>
  <main class="home-page">

    <!-- =========================================
         HOME HERO SECTION
    ========================================== -->
    <section class="home-hero">
      <div class="home-hero-content">
        <span class="home-label">
          EVERYTHING FOR YOUR BOARDING LIFE
        </span>

        <h1>
          Make Your Boarding Life
          <span>More Comfortable.</span>
        </h1>

        <p class="home-description">
          Temukan berbagai kebutuhan kos dalam satu tempat.
          Mulai dari perlengkapan kamar hingga kebutuhan sehari-hari,
          tersedia dalam pilihan baru dan pre-loved.
        </p>

        <div class="home-hero-buttons">
          <RouterLink to="/products" class="home-primary-btn">
            Explore Products <span>→</span>
          </RouterLink>
        </div>

        <div class="home-highlights">
          <div>
            <strong>New & Pre-loved</strong>
            <span>Pilihan sesuai kebutuhan</span>
          </div>

          <div>
            <strong>Affordable</strong>
            <span>Lebih ramah di kantong</span>
          </div>
        </div>
      </div>

      <div class="home-hero-visual">
        <img
          src="https://images.unsplash.com/photo-1616486338812-3dadae4b4ace?w=1000"
          alt="Interior kamar minimalis yang nyaman"
        />

        <div class="home-image-note">
          <span>YOUR SPACE, YOUR COMFORT</span>
          <strong>Make it feel like home.</strong>
        </div>
      </div>
    </section>


    <!-- =========================================
         HOME CATEGORY SECTION
    ========================================== -->
    <section class="home-categories">
      <div class="home-section-heading">
        <div>
          <span class="home-label">SHOP BY CATEGORY</span>
          <h2>Everything You Need</h2>
          <p>Temukan kebutuhan kos berdasarkan kategorinya.</p>
        </div>

        <RouterLink to="/products" class="home-text-link">
          View All Categories →
        </RouterLink>
      </div>

      <div class="home-category-grid">
        <RouterLink
          v-for="category in categories"
          :key="category.id"
          to="/products"
          class="home-category-card"
        >
          <span class="home-category-icon">{{ infoOf(category.name).icon }}</span>
          <div>
            <h3>{{ category.name }}</h3>
            <p>{{ infoOf(category.name).description }}</p>
          </div>
          <span class="home-category-arrow">↗</span>
        </RouterLink>
      </div>
    </section>


    <!-- =========================================
         HOME FEATURED PRODUCTS SECTION
    ========================================== -->
    <section class="home-featured">
      <div class="home-section-heading">
        <div>
          <span class="home-label">OUR COLLECTION</span>
          <h2>Find Your Essentials</h2>
          <p>Pilihan perlengkapan untuk kehidupan kos yang lebih nyaman.</p>
        </div>

        <RouterLink to="/products" class="home-text-link">
          View All Products →
        </RouterLink>
      </div>

      <div class="home-product-grid">

        <RouterLink
          v-for="product in featured"
          :key="product.id"
          :to="`/products/${product.id}`"
          class="home-product-card"
        >
          <div class="home-product-image">
            <img :src="product.image" :alt="product.name" />
            <span
              class="home-product-tag"
              :class="{ preloved: product.condition === 'Pre-loved' }"
            >
              {{ product.condition.toUpperCase() }}
            </span>
          </div>

          <div class="home-product-info">
            <span>{{ product.category.toUpperCase() }}</span>
            <h3>{{ product.name }}</h3>
            <strong>Rp{{ product.price.toLocaleString('id-ID') }}</strong>
          </div>
        </RouterLink>

      </div>

      <p v-if="featured.length === 0" class="empty-result">
        Produk belum tersedia.
      </p>
    </section>


    <!-- =========================================
         HOME PROMO BANNER
    ========================================== -->
    <section class="home-banner">
      <div>
        <span class="home-label">MAKE THE MOST OF YOUR SPACE</span>
        <h2>A little comfort goes a long way.</h2>
        <p>
          Lengkapi ruang kosmu dengan barang yang tepat,
          tanpa harus mengeluarkan banyak biaya.
        </p>
      </div>

      <RouterLink to="/products" class="home-banner-btn">
        Start Shopping →
      </RouterLink>
    </section>

  </main>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { RouterLink } from 'vue-router'
import { api } from '../api'

const categories = ref([])
const featured = ref([])

// Ikon dan keterangan kategori (tidak disimpan di database)
const categoryInfo = {
  'Room Essentials': { icon: '🛏️', description: 'Perlengkapan kamar' },
  'Kitchen & Dining': { icon: '🍽️', description: 'Peralatan makan dan dapur' },
  'Cleaning Supplies': { icon: '🧹', description: 'Perlengkapan kebersihan' },
  'Storage & Organizer': { icon: '📦', description: 'Penyimpanan lebih praktis' }
}

function infoOf(name) {
  return categoryInfo[name] || { icon: '📦', description: '' }
}

onMounted(async () => {
  try {
    const [categoryList, productList] = await Promise.all([
      api.getCategories(),
      api.getProducts()
    ])

    categories.value = categoryList
    featured.value = productList
      .filter(product => product.stock > 0)
      .slice(0, 3)
  } catch (error) {
    // Kalau backend belum jalan, bagian ini dibiarkan kosong
  }
})
</script>