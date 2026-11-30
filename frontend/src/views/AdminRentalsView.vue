
<template>
  <main class="admin-layout">

    <!-- SIDEBAR -->
    <aside class="admin-sidebar">
      <RouterLink to="/admin" class="admin-logo">
        KOST<span>KIT.</span>
      </RouterLink>

      <div class="sidebar-label">MENU</div>

      <nav class="sidebar-menu">
        <RouterLink to="/admin" class="sidebar-link">
          <span>▦</span> Dashboard
        </RouterLink>
        <RouterLink to="/admin/products" class="sidebar-link">
          <span>□</span> Products
        </RouterLink>
        <RouterLink to="/admin/orders" class="sidebar-link">
          <span>▤</span> Orders
        </RouterLink>
        <RouterLink to="/admin/rentals" class="sidebar-link">
          <span>📦</span> Rental Requests
        </RouterLink>
        <RouterLink to="/admin/trade-ins" class="sidebar-link">
          <span>♻️</span> Trade-In Requests
        </RouterLink>
      </nav>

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

      <header class="admin-topbar">
        <div>
          <h1>Rental Management</h1>
        </div>
        <div class="admin-topbar-right">
          <span class="admin-date">{{ currentDate }}</span>
          <div class="topbar-avatar">A</div>
        </div>
      </header>

      <div class="management-content">

        <!-- PAGE HEADING -->
        <section class="management-heading">
          <div>
            <p class="admin-eyebrow">STORE MANAGEMENT</p>
            <h2>Rental Requests</h2>
            <p>Manage and monitor rental requests from your customers.</p>
          </div>
          <div class="management-heading-icon">📦</div>
        </section>

        <!-- STATISTICS -->
        <section class="management-stats">
          <div class="management-stat-card">
            <div class="management-stat-icon">▤</div>
            <div>
              <span>Total Requests</span>
              <h3>{{ rentals.length }}</h3>
            </div>
          </div>

          <div class="management-stat-card">
            <div class="management-stat-icon pending-icon">◷</div>
            <div>
              <span>Pending</span>
              <h3>{{ countStatus('Pending') }}</h3>
            </div>
          </div>

          <div class="management-stat-card">
            <div class="management-stat-icon approved-icon">✓</div>
            <div>
              <span>Approved</span>
              <h3>{{ countStatus('Approved') }}</h3>
            </div>
          </div>

          <div class="management-stat-card">
            <div class="management-stat-icon completed-icon">★</div>
            <div>
              <span>Completed</span>
              <h3>{{ countStatus('Completed') }}</h3>
            </div>
          </div>
        </section>

        <!-- RENTAL TABLE -->
        <section class="management-panel">
          <div class="management-panel-header">
            <div>
              <h3>All Rental Requests</h3>
              <p>Review customer rental details and manage request status.</p>
            </div>
            <span class="management-count">
              {{ rentals.length }} Requests
            </span>
          </div>

          <div v-if="rentals.length" class="management-table-wrapper">
            <table class="management-table">
              <thead>
                <tr>
                  <th>Customer</th>
                  <th>Rental Item</th>
                  <th>Rental Period</th>
                  <th>Total Price</th>
                  <th>Status</th>
                  <th>Update</th>
                </tr>
              </thead>

              <tbody>
                <tr v-for="rental in rentals" :key="rental.id">
                  <td>
                    <div class="management-customer">
                      <div class="customer-initial">
                        {{ (rental.customerName || 'C').charAt(0).toUpperCase() }}
                      </div>
                      <div>
                        <strong>{{ rental.customerName || 'Customer' }}</strong>
                        <small>{{ rental.customerEmail }}</small>
                      </div>
                    </div>
                  </td>

                  <td>
                    <strong>{{ rental.itemName }}</strong>
                    <small>{{ rental.duration }} day(s)</small>
                  </td>

                  <td>
                    <strong>{{ formatDate(rental.startDate) }}</strong>
                    <small>Until {{ formatDate(rental.endDate) }}</small>
                  </td>

                  <td class="management-price">
                    {{ formatPrice(rental.total) }}
                  </td>

                  <td>
                    <span
                      class="management-status"
                      :class="statusClass(rental.status)"
                    >
                      {{ rental.status }}
                    </span>
                  </td>

                  <td>
                    <select
                      :value="rental.status"
                      class="management-select"
                      @change="updateStatus(rental.id, $event.target.value)"
                    >
                      <option value="Pending">Pending</option>
                      <option value="Approved">Approved</option>
                      <option value="Ongoing">Ongoing</option>
                      <option value="Completed">Completed</option>
                      <option value="Rejected">Rejected</option>
                    </select>
                  </td>
                </tr>
              </tbody>
            </table>
          </div>

          <div v-else class="management-empty">
            <div>📦</div>
            <h3>No Rental Requests Yet</h3>
            <p>Customer rental submissions will appear here.</p>
          </div>
        </section>

      </div>

      <footer class="admin-footer">
        © 2026 KOSTKIT. Admin Dashboard.
      </footer>
    </section>
  </main>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { RouterLink, useRouter } from 'vue-router'
import { useAuthStore } from '../stores/auth'

const router = useRouter()
const authStore = useAuthStore()

const rentals = ref([])

const currentDate = new Date().toLocaleDateString('en-GB', {
  day: 'numeric',
  month: 'long',
  year: 'numeric'
})

// Load rental requests
function loadRentals() {
  rentals.value = JSON.parse(
    localStorage.getItem('kostkit-rentals') || '[]'
  )
}

// Update rental status
function updateStatus(id, newStatus) {
  rentals.value = rentals.value.map(rental =>
    rental.id === id
      ? { ...rental, status: newStatus }
      : rental
  )

  localStorage.setItem(
    'kostkit-rentals',
    JSON.stringify(rentals.value)
  )
}

// Count by status
function countStatus(status) {
  return rentals.value.filter(
    rental => rental.status === status
  ).length
}

// Status styling
function statusClass(status) {
  return (status || 'Pending').toLowerCase()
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

  return new Date(date + 'T00:00:00').toLocaleDateString('en-GB', {
    day: 'numeric',
    month: 'short',
    year: 'numeric'
  })
}

// Logout
function handleLogout() {
  authStore.logout()
  router.push('/login')
}

onMounted(loadRentals)
</script>
