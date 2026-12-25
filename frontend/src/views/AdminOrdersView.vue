<template>
  <main class="admin-layout">
    <aside class="admin-sidebar">
      <RouterLink to="/admin" class="admin-logo">
        KOST<span>KIT.</span>
      </RouterLink>

      <p class="sidebar-label">MENU</p>

      <nav class="sidebar-menu">
        <RouterLink to="/admin" class="sidebar-link"><span>▦</span> Dashboard</RouterLink>
        <RouterLink to="/admin/products" class="sidebar-link"><span>□</span> Products</RouterLink>
        <RouterLink to="/admin/orders" class="sidebar-link"><span>▤</span> Orders</RouterLink>
        <RouterLink to="/admin/rentals" class="sidebar-link"><span>📦</span> Rental Requests</RouterLink>
        <RouterLink to="/admin/trade-ins" class="sidebar-link"><span>♻</span> Trade-In Requests</RouterLink>
      </nav>

      <div class="sidebar-bottom">
        <div class="admin-profile">
          <div class="admin-avatar">A</div>
          <div>
            <strong>Administrator</strong>
            <small>Admin Account</small>
          </div>
        </div>
        <button class="sidebar-logout" @click="handleLogout">Logout</button>
      </div>
    </aside>

    <section class="admin-main">
      <header class="admin-topbar">
        <h1>Order Management</h1>
        <div class="admin-topbar-right">
          <span class="admin-date">{{ currentDate }}</span>
          <div class="topbar-avatar">A</div>
        </div>
      </header>

      <div class="management-content">
        <!-- HEADING -->
        <section class="management-heading">
          <div>
            <p class="admin-eyebrow">STORE MANAGEMENT</p>
            <h2>Customer Orders</h2>
            <p>Monitor customer purchases and manage order status.</p>
          </div>
          <div class="management-heading-icon">🛍</div>
        </section>

        <p
          v-if="errorMessage"
          style="color: #b3261e; font-size: 14px; margin: 0 0 16px"
        >
          {{ errorMessage }}
        </p>

        <!-- STATISTICS -->
        <section class="management-stats">
          <div class="management-stat-card">
            <div>
              <span>Total Orders</span>
              <h3>{{ orders.length }}</h3>
              <small>All customer orders</small>
            </div>
            <div class="management-stat-icon">🛍</div>
          </div>

          <div class="management-stat-card">
            <div>
              <span>Pending</span>
              <h3>{{ countStatus('pending') }}</h3>
              <small>Waiting for confirmation</small>
            </div>
            <div class="management-stat-icon pending-icon">◷</div>
          </div>

          <div class="management-stat-card">
            <div>
              <span>Processing</span>
              <h3>{{ countStatus('processing') }}</h3>
              <small>Being prepared</small>
            </div>
            <div class="management-stat-icon approved-icon">▤</div>
          </div>

          <div class="management-stat-card">
            <div>
              <span>Completed</span>
              <h3>{{ countStatus('completed') }}</h3>
              <small>Successfully delivered</small>
            </div>
            <div class="management-stat-icon completed-icon">✓</div>
          </div>
        </section>

        <!-- ORDERS TABLE -->
        <section class="management-panel">
          <div class="management-panel-header">
            <div>
              <h3>All Orders</h3>
              <p>View customer purchases and update their order status.</p>
            </div>
            <span class="management-count">{{ orders.length }} Orders</span>
          </div>

          <div v-if="loading" class="management-empty">
            <h3>Loading orders...</h3>
          </div>

          <div v-else-if="orders.length" class="management-table-wrapper">
            <table class="management-table orders-management-table">
              <thead>
                <tr>
                  <th>Order ID</th>
                  <th>Customer</th>
                  <th>Items</th>
                  <th>Total</th>
                  <th>Payment</th>
                  <th>Order Date</th>
                  <th>Status</th>
                </tr>
              </thead>

              <tbody>
                <tr v-for="order in orders" :key="order.id">
                  <td>
                    <strong class="order-id">#{{ order.id }}</strong>
                  </td>

                  <td>
                    <div class="management-customer">
                      <div class="customer-initial">
                        {{ (order.customer_name || 'C').charAt(0).toUpperCase() }}
                      </div>
                      <div>
                        <strong>{{ order.customer_name || 'Customer' }}</strong>
                        <small>{{ order.customer_email || '-' }}</small>
                      </div>
                    </div>
                  </td>

                  <td>
                    <div class="order-items">
                      <strong>{{ getItemSummary(order) }}</strong>
                    </div>
                  </td>

                  <td>
                    <strong class="order-total">
                      {{ formatPrice(order.total) }}
                    </strong>
                  </td>

                  <td>
                    <span
                      class="order-status"
                      :class="order.payment_status === 'paid' ? 'completed' : 'pending'"
                    >
                      {{ capitalize(order.payment_status) }}
                    </span>
                  </td>

                  <td>
                    <span class="management-date">
                      {{ formatDate(order.created_at) }}
                    </span>
                  </td>

                  <td>
                    <select
                      class="management-select"
                      :value="order.status"
                      @change="updateStatus(order, $event.target.value)"
                    >
                      <option value="pending">Pending</option>
                      <option value="processing">Processing</option>
                      <option value="shipped">Shipped</option>
                      <option value="completed">Completed</option>
                      <option value="cancelled">Cancelled</option>
                    </select>
                  </td>
                </tr>
              </tbody>
            </table>
          </div>

          <div v-else class="management-empty">
            <div>🛍</div>
            <h3>No Orders Yet</h3>
            <p>Customer orders will appear here after checkout.</p>
          </div>
        </section>
      </div>

      <footer class="admin-footer">© 2026 KOSTKIT. Admin Dashboard.</footer>
    </section>
  </main>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { RouterLink, useRouter } from 'vue-router'
import { useAuthStore } from '../stores/auth'
import { api } from '../api'

const router = useRouter()
const authStore = useAuthStore()

const orders = ref([])
const products = ref([])
const loading = ref(true)
const errorMessage = ref('')

const currentDate = new Date().toLocaleDateString('en-US', {
  weekday: 'short',
  day: 'numeric',
  month: 'short',
  year: 'numeric'
})

// Load orders dari backend
async function loadOrders() {
  errorMessage.value = ''

  try {
    const [orderList, productList] = await Promise.all([
      api.allOrders(),
      api.getProducts()
    ])
    orders.value = orderList
    products.value = productList
  } catch (error) {
    errorMessage.value = 'Gagal memuat pesanan: ' + error.message
  } finally {
    loading.value = false
  }
}

// Update status pesanan lewat backend
async function updateStatus(order, newStatus) {
  errorMessage.value = ''

  try {
    const updated = await api.updateOrderStatus(order.id, newStatus)
    order.status = updated.status
  } catch (error) {
    errorMessage.value = error.message
    await loadOrders()
  }
}

function productOf(id) {
  return products.value.find(product => product.id === id)
}

// Order items
function getItemSummary(order) {
  const items = order.items || []

  if (!items.length) return 'Order items'

  const first = items[0]
  const name = productOf(first.product_id)?.name || `Product #${first.product_id}`

  if (items.length === 1) {
    return `${name} × ${first.quantity}`
  }

  return `${name} × ${first.quantity} + ${items.length - 1} more`
}

function countStatus(status) {
  return orders.value.filter(order => order.status === status).length
}

function capitalize(text) {
  if (!text) return ''
  return text.charAt(0).toUpperCase() + text.slice(1)
}

// Format price
function formatPrice(price) {
  return new Intl.NumberFormat('id-ID', {
    style: 'currency',
    currency: 'IDR',
    maximumFractionDigits: 0
  }).format(Number(price) || 0)
}

// Format date
function formatDate(date) {
  if (!date) return '-'

  const parsedDate = new Date(date)

  if (Number.isNaN(parsedDate.getTime())) return '-'

  return parsedDate.toLocaleDateString('en-GB', {
    day: '2-digit',
    month: 'short',
    year: 'numeric'
  })
}

// Logout
function handleLogout() {
  authStore.logout()
  router.push('/login')
}

onMounted(loadOrders)
</script>