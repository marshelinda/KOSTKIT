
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
              <h3>{{ countStatus('Pending') }}</h3>
              <small>Waiting for confirmation</small>
            </div>
            <div class="management-stat-icon pending-icon">◷</div>
          </div>

          <div class="management-stat-card">
            <div>
              <span>Processing</span>
              <h3>{{ countStatus('Processing') }}</h3>
              <small>Being prepared</small>
            </div>
            <div class="management-stat-icon approved-icon">▤</div>
          </div>

          <div class="management-stat-card">
            <div>
              <span>Completed</span>
              <h3>{{ countStatus('Completed') }}</h3>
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

          <div v-if="orders.length" class="management-table-wrapper">
            <table class="management-table orders-management-table">
              <thead>
                <tr>
                  <th>Order ID</th>
                  <th>Customer</th>
                  <th>Items</th>
                  <th>Total</th>
                  <th>Order Date</th>
                  <th>Status</th>
                </tr>
              </thead>

              <tbody>
                <tr v-for="(order, index) in orders" :key="order.id || order.orderId || index">
                  <td>
                    <strong class="order-id">
                      {{ order.orderId || order.id || `ORD-${index + 1}` }}
                    </strong>
                  </td>

                  <td>
                    <div class="management-customer">
                      <div class="customer-initial">
                        {{ (getCustomerName(order) || 'C').charAt(0).toUpperCase() }}
                      </div>
                      <div>
                        <strong>{{ getCustomerName(order) }}</strong>
                        <small>{{ getCustomerEmail(order) }}</small>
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
                      {{ formatPrice(getOrderTotal(order)) }}
                    </strong>
                  </td>

                  <td>
                    <span class="management-date">
                      {{ formatDate(order.date || order.createdAt) }}
                    </span>
                  </td>

                  <!-- ONE STATUS COLUMN -->
                  <td>
                    <select
                      class="management-select"
                      :value="order.status || 'Pending'"
                      @change="updateStatus(index, $event.target.value)"
                    >
                      <option value="Pending">Pending</option>
                      <option value="Processing">Processing</option>
                      <option value="Shipped">Shipped</option>
                      <option value="Completed">Completed</option>
                      <option value="Cancelled">Cancelled</option>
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

const router = useRouter()
const authStore = useAuthStore()

const orders = ref([])

const currentDate = new Date().toLocaleDateString('en-US', {
  weekday: 'short',
  day: 'numeric',
  month: 'short',
  year: 'numeric'
})

// Load customer orders
function loadOrders() {
  orders.value = JSON.parse(
    localStorage.getItem('kostkit-orders') || '[]'
  )
}

// Update existing order status only
function updateStatus(index, newStatus) {
  if (!orders.value[index]) return

  orders.value[index].status = newStatus

  localStorage.setItem(
    'kostkit-orders',
    JSON.stringify(orders.value)
  )
}

// Customer information
function getCustomerName(order) {
  return (
    order.customerName ||
    order.name ||
    order.user?.name ||
    order.customer?.name ||
    'Customer'
  )
}

function getCustomerEmail(order) {
  return (
    order.customerEmail ||
    order.email ||
    order.user?.email ||
    order.customer?.email ||
    '-'
  )
}

// Order items
function getItemSummary(order) {
  const items = order.items || order.products || []

  if (Array.isArray(items) && items.length) {
    const firstItem = items[0]
    const name = firstItem.name || firstItem.productName || firstItem.title || 'Product'
    const quantity = firstItem.quantity || 1

    if (items.length === 1) {
      return `${name} × ${quantity}`
    }

    return `${name} × ${quantity} + ${items.length - 1} more`
  }

  return order.itemName || order.productName || 'Order items'
}

// Total price
function getOrderTotal(order) {
  return (
    order.total ??
    order.totalPrice ??
    order.grandTotal ??
    order.amount ??
    0
  )
}

// Count status
function countStatus(status) {
  return orders.value.filter(
    order => (order.status || 'Pending') === status
  ).length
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
