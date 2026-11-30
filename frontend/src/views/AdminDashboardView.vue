
<template>
  <main class="admin-layout">

    <!-- SIDEBAR -->
    <aside class="admin-sidebar">
      <RouterLink to="/admin" class="admin-logo">
        KOST<span>KIT.</span>
      </RouterLink>

      <div class="sidebar-label">MENU</div>

      <nav class="sidebar-menu">
        <RouterLink to="/admin" class="sidebar-link" end>
          <span>▦</span>
          Dashboard
        </RouterLink>

        <RouterLink to="/admin/products" class="sidebar-link">
          <span>□</span>
          Products
        </RouterLink>

        <RouterLink to="/admin/orders" class="sidebar-link">
          <span>▤</span>
          Orders
        </RouterLink>

        <RouterLink to="/admin/rentals" class="sidebar-link">
          <span>📦</span>
          Rental Requests
        </RouterLink>

        <RouterLink to="/admin/trade-ins" class="sidebar-link">
          <span>♻️</span>
          Trade-In Requests
        </RouterLink>
      </nav>

      <!-- ADMIN PROFILE -->
      <div class="sidebar-bottom">
        <div class="admin-profile">
          <div class="admin-avatar">A</div>
          <div>
            <strong>Administrator</strong>
            <small>Admin Account</small>
          </div>
        </div>

        <button class="sidebar-logout" @click="handleLogout">
          Logout
        </button>
      </div>
    </aside>


    <!-- MAIN CONTENT -->
    <section class="admin-main">

      <!-- TOP HEADER -->
      <header class="admin-topbar">
        <div>
          <h1>Dashboard Overview</h1>
        </div>

        <div class="admin-topbar-right">
          <span class="admin-date">{{ currentDate }}</span>
          <div class="topbar-avatar">A</div>
        </div>
      </header>


      <!-- WELCOME -->
      <section class="admin-welcome">
        <div>
          <p>WELCOME BACK, ADMIN!</p>
          <h2>Manage your store with ease.</h2>
          <span>
            Here's what's happening with your KOSTKIT store today.
          </span>
        </div>

        <div class="welcome-icon">✦</div>
      </section>


      <!-- STATISTICS -->
      <section class="admin-stats">

        <div class="stat-card">
          <div class="stat-top">
            <span>Total Revenue</span>
            <div class="stat-icon revenue-icon">Rp</div>
          </div>
          <h2>Rp 8.450.000</h2>
          <small class="stat-note">From completed orders</small>
        </div>

        <div class="stat-card">
          <div class="stat-top">
            <span>Total Activities</span>
            <div class="stat-icon orders-icon">▤</div>
          </div>
          <h2>{{ totalActivities }}</h2>
          <small class="stat-note">Orders, rentals, and trade-ins</small>
        </div>

        <div class="stat-card">
          <div class="stat-top">
            <span>Total Products</span>
            <div class="stat-icon products-icon">□</div>
          </div>
          <h2>48</h2>
          <small class="stat-note">Active products</small>
        </div>

        <div class="stat-card">
          <div class="stat-top">
            <span>Total Customers</span>
            <div class="stat-icon customers-icon">♙</div>
          </div>
          <h2>89</h2>
          <small class="stat-note">Registered customers</small>
        </div>

      </section>


      <!-- SALES OVERVIEW -->
      <section class="admin-panel sales-panel">

        <div class="panel-header">
          <div>
            <h3>Sales Overview</h3>
            <p>Monthly sales performance</p>
          </div>

          <span class="chart-period">Last 7 Months</span>
        </div>

        <div class="sales-chart">
          <div class="chart-y-axis">
            <span>10M</span>
            <span>7.5M</span>
            <span>5M</span>
            <span>2.5M</span>
            <span>0</span>
          </div>

          <div class="chart-content">
            <div class="chart-grid">
              <span></span>
              <span></span>
              <span></span>
              <span></span>
              <span></span>
            </div>

            <div class="chart-bars">
              <div
                v-for="item in salesData"
                :key="item.month"
                class="chart-item"
              >
                <div class="bar-wrapper">
                  <div
                    class="chart-bar"
                    :style="{ height: item.height + '%' }"
                    :title="item.value"
                  ></div>
                </div>

                <span>{{ item.month }}</span>
              </div>
            </div>
          </div>
        </div>

        <div class="chart-legend">
          <span></span>
          Monthly Revenue
        </div>

      </section>


      <!-- RECENT PRODUCT ORDERS -->
      <section class="admin-panel recent-orders-panel">

        <div class="panel-header">
          <div>
            <h3>Recent Product Orders</h3>
            <p>Latest purchases from customers</p>
          </div>

          <RouterLink to="/admin/orders" class="view-all-link">
            View All →
          </RouterLink>
        </div>

        <div class="admin-table-wrapper">
          <table class="dashboard-table">
            <thead>
              <tr>
                <th>Order ID</th>
                <th>Customer</th>
                <th>Date</th>
                <th>Total</th>
                <th>Status</th>
              </tr>
            </thead>

            <tbody>
              <tr v-for="order in recentOrders" :key="order.key">
                <td class="order-id">{{ order.reference }}</td>
                <td>{{ order.customer }}</td>
                <td>{{ order.date }}</td>
                <td>{{ order.total }}</td>
                <td>
                  <span
                    class="order-status"
                    :class="order.status.toLowerCase()"
                  >
                    {{ order.status }}
                  </span>
                </td>
              </tr>

              <tr v-if="recentOrders.length === 0">
                <td colspan="5" class="activity-empty">
                  No product orders yet.
                </td>
              </tr>
            </tbody>
          </table>
        </div>

      </section>


      <!-- RECENT RENTAL REQUESTS -->
      <section class="admin-panel recent-orders-panel">

        <div class="panel-header">
          <div>
            <h3>Recent Rental Requests</h3>
            <p>Latest rental submissions from customers</p>
          </div>

          <RouterLink to="/admin/rentals" class="view-all-link">
            View All →
          </RouterLink>
        </div>

        <div class="admin-table-wrapper">
          <table class="dashboard-table">
            <thead>
              <tr>
                <th>Rental ID</th>
                <th>Customer</th>
                <th>Item</th>
                <th>Rental Period</th>
                <th>Total</th>
                <th>Status</th>
              </tr>
            </thead>

            <tbody>
              <tr v-for="rental in recentRentals" :key="rental.key">
                <td class="order-id">{{ rental.reference }}</td>
                <td>{{ rental.customer }}</td>
                <td>{{ rental.item }}</td>
                <td>{{ rental.period }}</td>
                <td>{{ rental.total }}</td>
                <td>
                  <span
                    class="order-status"
                    :class="rental.status.toLowerCase()"
                  >
                    {{ rental.status }}
                  </span>
                </td>
              </tr>

              <tr v-if="recentRentals.length === 0">
                <td colspan="6" class="activity-empty">
                  No rental requests yet.
                </td>
              </tr>
            </tbody>
          </table>
        </div>

      </section>


      <!-- RECENT TRADE-IN REQUESTS -->
      <section class="admin-panel recent-orders-panel">

        <div class="panel-header">
          <div>
            <h3>Recent Trade-In Requests</h3>
            <p>Latest item exchange submissions</p>
          </div>

          <RouterLink to="/admin/trade-ins" class="view-all-link">
            View All →
          </RouterLink>
        </div>

        <div class="admin-table-wrapper">
          <table class="dashboard-table">
            <thead>
              <tr>
                <th>Trade-In ID</th>
                <th>Customer</th>
                <th>Item Submitted</th>
                <th>Desired Item</th>
                <th>Date</th>
                <th>Status</th>
              </tr>
            </thead>

            <tbody>
              <tr v-for="request in recentTradeIns" :key="request.key">
                <td class="order-id">{{ request.reference }}</td>
                <td>{{ request.customer }}</td>
                <td>{{ request.item }}</td>
                <td>{{ request.desiredItem }}</td>
                <td>{{ request.date }}</td>
                <td>
                  <span
                    class="order-status"
                    :class="request.status.toLowerCase()"
                  >
                    {{ request.status }}
                  </span>
                </td>
              </tr>

              <tr v-if="recentTradeIns.length === 0">
                <td colspan="6" class="activity-empty">
                  No trade-in requests yet.
                </td>
              </tr>
            </tbody>
          </table>
        </div>

      </section>


      <!-- FOOTER -->
      <footer class="admin-footer">
        © 2026 KOSTKIT. Admin Dashboard.
      </footer>

    </section>
  </main>
</template>


<script setup>
// Vue
import { ref, computed, onMounted } from 'vue'

// Vue Router
import { RouterLink, useRouter } from 'vue-router'

// Authentication Store
import { useAuthStore } from '../stores/auth'

const router = useRouter()
const authStore = useAuthStore()

// Current Date
const currentDate = new Date().toLocaleDateString('en-GB', {
  day: 'numeric',
  month: 'long',
  year: 'numeric'
})

// Sales Chart Data (Demo)
const salesData = [
  { month: 'May', height: 35, value: 'Rp 3.5M' },
  { month: 'Jun', height: 48, value: 'Rp 4.8M' },
  { month: 'Jul', height: 42, value: 'Rp 4.2M' },
  { month: 'Aug', height: 65, value: 'Rp 6.5M' },
  { month: 'Sep', height: 55, value: 'Rp 5.5M' },
  { month: 'Oct', height: 78, value: 'Rp 7.8M' },
  { month: 'Nov', height: 85, value: 'Rp 8.5M' }
]

// Activity Data
const orders = ref([])
const rentals = ref([])
const tradeIns = ref([])

// Total Activities
const totalActivities = computed(() => {
  return orders.value.length +
    rentals.value.length +
    tradeIns.value.length
})

// Load Data from LocalStorage
function loadActivities() {
  orders.value = JSON.parse(
    localStorage.getItem('kostkit-orders') || '[]'
  )

  rentals.value = JSON.parse(
    localStorage.getItem('kostkit-rentals') || '[]'
  )

  tradeIns.value = JSON.parse(
    localStorage.getItem('kostkit-tradeins') || '[]'
  )
}

// Format Date
function formatDate(date) {
  if (!date) return '-'

  const parsedDate = new Date(
    /^\d{4}-\d{2}-\d{2}$/.test(date)
      ? date + 'T00:00:00'
      : date
  )

  if (isNaN(parsedDate.getTime())) return '-'

  return parsedDate.toLocaleDateString('en-GB', {
    day: 'numeric',
    month: 'short',
    year: 'numeric'
  })
}

// Get Timestamp for Sorting
function getTimestamp(date) {
  if (!date) return 0

  const parsedDate = new Date(
    /^\d{4}-\d{2}-\d{2}$/.test(date)
      ? date + 'T00:00:00'
      : date
  )

  return isNaN(parsedDate.getTime())
    ? 0
    : parsedDate.getTime()
}

// Format Price
function formatPrice(price) {
  if (price === undefined || price === null || price === '') {
    return '-'
  }

  if (typeof price === 'string' && price.includes('Rp')) {
    return price
  }

  return new Intl.NumberFormat('id-ID', {
    style: 'currency',
    currency: 'IDR',
    maximumFractionDigits: 0
  }).format(Number(price) || 0)
}


// RECENT PRODUCT ORDERS
const recentOrders = computed(() => {
  return orders.value
    .map((order, index) => ({
      key: `order-${order.id || index}`,
      reference: order.id
        ? `#${order.id}`
        : `#ORDER-${index + 1}`,
      customer:
        order.customer?.name ||
        order.customerName ||
        order.customer?.email ||
        '-',
      date: formatDate(order.date || order.createdAt),
      timestamp: getTimestamp(order.date || order.createdAt),
      total: formatPrice(order.total),
      status: order.status || 'Pending'
    }))
    .sort((a, b) => b.timestamp - a.timestamp)
    .slice(0, 5)
})


// RECENT RENTAL REQUESTS
const recentRentals = computed(() => {
  return rentals.value
    .map((rental, index) => ({
      key: `rental-${rental.id || index}`,
      reference: `#RENT-${rental.id || index + 1}`,
      customer: rental.customerName || rental.customerEmail || '-',
      item: rental.itemName || '-',
      period: `${formatDate(rental.startDate)} - ${formatDate(rental.endDate)}`,
      total: formatPrice(rental.total),
      timestamp: getTimestamp(rental.date || rental.createdAt),
      status: rental.status || 'Pending'
    }))
    .sort((a, b) => b.timestamp - a.timestamp)
    .slice(0, 5)
})


// RECENT TRADE-IN REQUESTS
const recentTradeIns = computed(() => {
  return tradeIns.value
    .map((request, index) => ({
      key: `tradein-${request.id || index}`,
      reference: `#TRADE-${request.id || index + 1}`,
      customer: request.customerName || request.customerEmail || '-',
      item: request.itemName || '-',
      desiredItem: request.desiredItem || '-',
      date: formatDate(request.date || request.createdAt),
      timestamp: getTimestamp(request.date || request.createdAt),
      status: request.status || 'Pending'
    }))
    .sort((a, b) => b.timestamp - a.timestamp)
    .slice(0, 5)
})


// Logout
function handleLogout() {
  authStore.logout()
  router.push('/login')
}

// Load Activities when Dashboard Opens
onMounted(loadActivities)
</script>
