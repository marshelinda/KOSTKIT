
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
        <RouterLink to="/products" class="home-category-card">
          <span class="home-category-icon">🛏️</span>
          <div>
            <h3>Room Essentials</h3>
            <p>Perlengkapan kamar</p>
          </div>
          <span class="home-category-arrow">↗</span>
        </RouterLink>

        <RouterLink to="/products" class="home-category-card">
          <span class="home-category-icon">🍽️</span>
          <div>
            <h3>Kitchen & Dining</h3>
            <p>Peralatan makan dan dapur</p>
          </div>
          <span class="home-category-arrow">↗</span>
        </RouterLink>

        <RouterLink to="/products" class="home-category-card">
          <span class="home-category-icon">🧹</span>
          <div>
            <h3>Cleaning Supplies</h3>
            <p>Perlengkapan kebersihan</p>
          </div>
          <span class="home-category-arrow">↗</span>
        </RouterLink>

        <RouterLink to="/products" class="home-category-card">
          <span class="home-category-icon">📦</span>
          <div>
            <h3>Storage & Organizer</h3>
            <p>Penyimpanan lebih praktis</p>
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

        <RouterLink to="/products" class="home-product-card">
          <div class="home-product-image">
            <img
              src="https://images.unsplash.com/photo-1598300056393-4aac492f4344?w=600"
              alt="Storage organizer"
            />
            <span class="home-product-tag">NEW</span>
          </div>

          <div class="home-product-info">
            <span>STORAGE & ORGANIZER</span>
            <h3>Storage Organizer</h3>
            <strong>Rp85.000</strong>
          </div>
        </RouterLink>

        <RouterLink to="/products" class="home-product-card">
          <div class="home-product-image">
            <img
              src="https://images.unsplash.com/photo-1507473885765-e6ed057f782c?w=600"
              alt="Minimalist desk lamp"
            />
            <span class="home-product-tag preloved">PRE-LOVED</span>
          </div>

          <div class="home-product-info">
            <span>ROOM ESSENTIALS</span>
            <h3>Minimalist Desk Lamp</h3>
            <strong>Rp55.000</strong>
          </div>
        </RouterLink>

        <RouterLink to="/products" class="home-product-card">
          <div class="home-product-image">
            <img
              src="https://images.unsplash.com/photo-1494438639946-1ebd1d20bf85?w=600"
              alt="Desk essentials"
            />
            <span class="home-product-tag">NEW</span>
          </div>

          <div class="home-product-info">
            <span>ROOM ESSENTIALS</span>
            <h3>Desk Essentials</h3>
            <strong>Rp120.000</strong>
          </div>
        </RouterLink>

      </div>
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
// Vue Router
import { RouterLink } from 'vue-router'
</script>
