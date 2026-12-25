<template>
  <main class="orders-page">

    <!-- PAGE HEADER -->
    <section class="orders-header">
      <p class="eyebrow">YOUR KOSTKIT ACCOUNT</p>
      <h1>My Activities</h1>
      <p>Track and manage your purchases, rentals, and exchanges.</p>
    </section>

    <section class="orders-content">

      <!-- ACTIVITY TABS -->
      <div class="activity-tabs">
        <button
          v-for="tab in tabs"
          :key="tab.value"
          :class="{ active: activeTab === tab.value }"
          @click="activeTab = tab.value"
        >
          {{ tab.label }}
        </button>
      </div>

      <!-- ORDERS TAB -->
      <template v-if="activeTab === 'orders'">

        <div class="orders-heading">
          <h2>Order History</h2>
          <span>{{ orders.length }} orders</span>
        </div>

        <p v-if="loading" class="result-count">Loading orders...</p>
        <p v-else-if="errorMessage" class="empty-result">{{ errorMessage }}</p>

        <div v-else-if="orders.length > 0" class="orders-list">
          <article
            v-for="order in orders"
            :key="order.id"
            class="order-card"
          >
            <div class="order-card-header">
              <div>
                <p class="order-label">ORDER ID</p>
                <strong>#{{ order.id }}</strong>
              </div>

              <span
                class="order-status"
                :class="order.status.toLowerCase()"
              >
                {{ capitalize(order.status) }}
              </span>
            </div>

            <div class="order-date">
              {{ formatDate(order.created_at) }}
            </div>

            <div
              v-for="item in order.items"
              :key="item.product_id"
              class="order-product"
            >
              <img
                v-if="productOf(item.product_id)?.image"
                :src="productOf(item.product_id).image"
                :alt="productOf(item.product_id).name"
              />

              <div class="order-product-info">
                <h3>{{ productOf(item.product_id)?.name || 'Product #' + item.product_id }}</h3>
                <p>
                  {{ productOf(item.product_id)?.condition || '' }}
                  · Quantity: {{ item.quantity }}
                </p>
                <strong>
                  Rp{{ (item.price * item.quantity).toLocaleString('id-ID') }}
                </strong>
              </div>
            </div>

            <div class="order-details">
              <div>
                <span>Payment Status</span>
                <strong>{{ capitalize(order.payment_status) }}</strong>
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
              <p style="white-space: pre-line">{{ order.address }}</p>
            </div>

            <button
              v-if="order.payment_status === 'unpaid' && order.status !== 'cancelled'"
              class="checkout-btn"
              :disabled="payingId === order.id"
              @click="payNow(order.id)"
            >
              {{ payingId === order.id ? 'Processing...' : 'Pay Now (Simulation)' }}
            </button>
          </article>
        </div>

        <div v-else class="activity-empty">
          <div class="empty-icon">📦</div>
          <h2>No orders yet</h2>
          <p>Your orders will appear here after checkout.</p>
          <RouterLink to="/products" class="checkout-btn">
            Explore Products
          </RouterLink>
        </div>

      </template>

      <!-- RENTAL TAB -->
      <template v-else-if="activeTab === 'rental'">

        <div class="orders-heading">
          <h2>Rental History</h2>
          <span>{{ rentals.length }} rentals</span>
        </div>

        <div v-if="rentals.length > 0" class="activity-list">

          <article
            v-for="rental in rentals"
            :key="rental.id"
            class="activity-card"
          >
            <div class="activity-card-info">
              <div class="activity-card-top">
                <span class="order-label">
                  RENTAL #{{ rental.id }}
                </span>

                <span
                  class="activity-status"
                  :class="rental.status.toLowerCase()"
                >
                  {{ rental.status }}
                </span>
              </div>

              <h3>{{ rental.itemName }}</h3>

              <p>
                {{ formatDate(rental.startDate) }}
                – {{ formatDate(rental.endDate) }}
              </p>

              <strong>
                Rp{{ Number(rental.total || 0).toLocaleString('id-ID') }}
              </strong>
            </div>
          </article>

        </div>

        <div v-else class="activity-empty">
          <div class="empty-icon">🛋️</div>
          <h2>No rentals yet</h2>
          <p>Your rental activities will appear here.</p>
          <RouterLink to="/rental" class="checkout-btn">
            Explore Rental
          </RouterLink>
        </div>

      </template>

      <!-- TRADE-IN TAB -->
      <template v-else-if="activeTab === 'tradein'">

        <div class="orders-heading">
          <h2>Trade-In History</h2>
          <span>{{ tradeIns.length }} requests</span>
        </div>

        <div v-if="tradeIns.length > 0" class="activity-list">

          <article
            v-for="request in tradeIns"
            :key="request.id"
            class="activity-card"
          >
            <div class="activity-card-info">

              <div class="activity-card-top">
                <span class="order-label">
                  REQUEST #{{ request.id }}
                </span>

                <span
                  class="activity-status"
                  :class="request.status.toLowerCase()"
                >
                  {{ request.status }}
                </span>
              </div>

              <h3>{{ request.itemName }}</h3>

              <p>
                {{ request.category }} · {{ request.condition }}
              </p>

              <div class="activity-exchange">
                <span>Looking for:</span>
                <strong>{{ request.desiredItem }}</strong>
              </div>

              <p class="activity-date">
                Submitted: {{ request.date }}
              </p>

            </div>
          </article>

        </div>

        <div v-else class="activity-empty">
          <div class="empty-icon">♻️</div>
          <h2>No Trade-In requests yet</h2>
          <p>Your exchange requests will appear here.</p>
          <RouterLink to="/trade-in" class="checkout-btn">
            Start Trade-In
          </RouterLink>
        </div>

      </template>

    </section>
  </main>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { RouterLink } from 'vue-router'
import { api } from '../api'

// Activity Tabs
const tabs = [
  { label: 'Orders', value: 'orders' },
  { label: 'Rental', value: 'rental' },
  { label: 'Trade-In', value: 'tradein' }
]

const activeTab = ref('orders')

// Activity Data
const orders = ref([])
const products = ref([])
const rentals = ref([])
const tradeIns = ref([])

const loading = ref(true)
const errorMessage = ref('')
const payingId = ref(null)

function productOf(id) {
  return products.value.find(product => product.id === id)
}

function capitalize(text) {
  if (!text) return ''
  return text.charAt(0).toUpperCase() + text.slice(1)
}

// Load Customer Activities
async function loadOrders() {
  loading.value = true
  errorMessage.value = ''

  try {
    const [orderList, productList] = await Promise.all([
      api.myOrders(),
      api.getProducts()
    ])
    orders.value = orderList
    products.value = productList
  } catch (error) {
    errorMessage.value = error.message || 'Gagal memuat pesanan.'
  } finally {
    loading.value = false
  }
}

function loadLocalActivities() {
  const user = JSON.parse(
    localStorage.getItem('kostkit-user') || 'null'
  )

  const email = user?.email

  const allRentals = JSON.parse(
    localStorage.getItem('kostkit-rentals') || '[]'
  )

  const allTradeIns = JSON.parse(
    localStorage.getItem('kostkit-tradeins') || '[]'
  )

  rentals.value = allRentals.filter(
    rental => rental.customerEmail === email
  )

  tradeIns.value = allTradeIns.filter(
    request => request.customerEmail === email
  )
}

// Simulated payment
async function payNow(orderId) {
  payingId.value = orderId

  try {
    await api.payOrder(orderId)
    await loadOrders()
  } catch (error) {
    errorMessage.value = error.message
  } finally {
    payingId.value = null
  }
}

// Format Date
function formatDate(date) {
  if (!date) return '-'

  const parsedDate = new Date(date)

  if (Number.isNaN(parsedDate.getTime())) return date

  return parsedDate.toLocaleDateString('id-ID', {
    day: 'numeric',
    month: 'long',
    year: 'numeric'
  })
}

onMounted(() => {
  loadOrders()
  loadLocalActivities()
})
</script>