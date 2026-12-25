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

      <p
        v-if="errorMessage"
        style="color: #b3261e; font-size: 14px; margin: 0 0 16px"
      >
        {{ errorMessage }}
      </p>


      <!-- STATISTICS -->
      <section class="admin-stats">

        <div class="stat-card">
          <div class="stat-top">
            <span>Total Revenue</span>
            <div class="stat-icon revenue-icon">Rp</div>
          </div>
          <h2>{{ formatPrice(stats.revenue) }}</h2>
          <small class="stat-note">From paid orders</small>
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
          <h2>{{ stats.total_products }}</h2>
          <small class="stat-note">Products in store</small>
        </div>

        <div class="stat-card">
          <div class="stat-top">
            <span>Total Customers</span>
            <div class="stat-icon customers-icon">♙</div>
          </div>
          <h2>{{ stats.total_customers }}</h2>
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
            <span v-for="(label, index) in yAxis" :key="index">{{ label }}</span>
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

        <p v-if="salesData.length === 0" class="stat-note" style="padding: 0 24px 12px">
          No paid orders yet.
        </p>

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
import { ref, computed, onMounted } from 'vue'
import { RouterLink, useRouter } from 'vue-router'
import { useAuthStore } from '../stores/auth'
import { api } from '../api'

const router = useRouter()
const authStore = useAuthStore()

const currentDate = new Date().toLocaleDateString('en-GB', {
  day: 'numeric',
  month: 'long',
  year: 'numeric'
})

const monthNames = [
  'Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun',
  'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec'
]

// Data dari backend
const stats = ref({
  revenue: 0,
  total_orders: 0,
  total_products: 0,
  total_customers: 0,
  monthly: []
})
const orders = ref([])
const errorMessage = ref('')

// Data rental dan trade-in (masih dari localStorage)
const rentals = ref([])
const tradeIns = ref([])

const totalActivities = computed(() => {
  return stats.value.total_orders +
    rentals.value.length +
    tradeIns.value.length
})

async function loadDashboard() {
  errorMessage.value = ''

  try {
    const [statsData, orderList] = await Promise.all([
      api.stats(),
      api.allOrders()
    ])
    stats.value = statsData
    orders.value = orderList
  } catch (error) {
    errorMessage.value =
      'Gagal memuat data dashboard: ' + error.message
  }

  rentals.value = JSON.parse(
    localStorage.getItem('kostkit-rentals') || '[]'
  )

  tradeIns.value = JSON.parse(
    localStorage.getItem('kostkit-tradeins') || '[]'
  )
}

// SALES CHART
const lastMonths = computed(() => stats.value.monthly.slice(-7))

const chartMax = computed(() =>
  Math.max(0, ...lastMonths.value.map(item => item.revenue))
)

const salesData = computed(() => {
  return lastMonths.value.map(item => ({
    month: monthNames[Number(item.month.split('-')[1]) - 1],
    height: chartMax.value
      ? Math.max((item.revenue / chartMax.value) * 100, 4)
      : 0,
    value: formatPrice(item.revenue)
  }))
})

function formatShort(number) {
  if (number >= 1000000) {
    return (number / 1000000).toFixed(1).replace('.0', '') + 'M'
  }
  if (number >= 1000) {
    return Math.round(number / 1000) + 'K'
  }
  return String(Math.round(number))
}

const yAxis = computed(() =>
  [1, 0.75, 0.5, 0.25, 0].map(f => formatShort(chartMax.value * f))
)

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

function capitalize(text) {
  if (!text) return ''
  return text.charAt(0).toUpperCase() + text.slice(1)
}


// RECENT PRODUCT ORDERS (dari backend)
const recentOrders = computed(() => {
  return orders.value.slice(0, 5).map(order => ({
    key: `order-${order.id}`,
    reference: `#${order.id}`,
    customer: order.customer_name || order.customer_email || '-',
    date: formatDate(order.created_at),
    total: formatPrice(order.total),
    status: capitalize(order.status) || 'Pending'
  }))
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

onMounted(loadDashboard)
</script>