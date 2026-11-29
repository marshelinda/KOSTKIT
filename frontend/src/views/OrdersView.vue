
<template>
  <main class="orders-page">
    <section class="orders-header">
      <p class="eyebrow">YOUR KOSTKIT ACCOUNT</p>
      <h1>My Orders</h1>
      <p>Track and manage your purchases in one place.</p>
    </section>

    <section class="orders-content">
      <div class="orders-heading">
        <h2>Order History</h2>
        <span>{{ orders.length }} orders</span>
      </div>

      <div v-if="orders.length > 0" class="orders-list">
        <article
          v-for="order in orders"
          :key="order.id"
          class="order-card"
        >
          <div class="order-card-header">
            <div>
              <p class="order-label">ORDER ID</p>
              <strong>{{ order.id }}</strong>
            </div>

            <span class="order-status" :class="order.orderStatus.toLowerCase()">
              {{ order.orderStatus }}
            </span>
          </div>

          <div class="order-date">
            {{ formatDate(order.date) }}
          </div>

          <div
            v-for="item in order.items"
            :key="item.id"
            class="order-product"
          >
            <img :src="item.image" :alt="item.name" />

            <div class="order-product-info">
              <h3>{{ item.name }}</h3>
              <p>{{ item.condition }} · Quantity: {{ item.quantity }}</p>
              <strong>
                Rp{{ (item.price * item.quantity).toLocaleString('id-ID') }}
              </strong>
            </div>
          </div>

          <div class="order-details">
            <div>
              <span>Payment Method</span>
              <strong>{{ order.paymentMethod }}</strong>
            </div>

            <div>
              <span>Payment Status</span>
              <strong>{{ order.paymentStatus }}</strong>
            </div>

            <div>
              <span>Total Payment</span>
              <strong class="order-total">
                Rp{{ order.total.toLocaleString('id-ID') }}
              </strong>
            </div>
          </div>

          <div class="order-address">
            <strong>Shipping Address</strong>
            <p>{{ order.customer.fullName }} · {{ order.customer.phone }}</p>
            <p>{{ order.customer.address }}</p>
          </div>
        </article>
      </div>

      <div v-else class="empty-orders">
        <div class="empty-icon">📦</div>
        <h2>No orders yet</h2>
        <p>Your orders will appear here after checkout.</p>
        <RouterLink to="/products" class="checkout-btn">
          Explore Products
        </RouterLink>
      </div>
    </section>
  </main>
</template>

<script setup>
import { ref } from 'vue'
import { RouterLink } from 'vue-router'

const orders = ref(
  JSON.parse(localStorage.getItem('kostkit-orders') || '[]')
)

function formatDate(date) {
  return new Date(date).toLocaleDateString('id-ID', {
    day: 'numeric',
    month: 'long',
    year: 'numeric'
  })
}
</script>
