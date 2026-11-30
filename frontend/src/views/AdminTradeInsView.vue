
<template>
  <main class="admin-layout">
    <!-- SIDEBAR -->
    <aside class="admin-sidebar">
      <RouterLink to="/admin" class="admin-logo">
        KOST<span>KIT.</span>
      </RouterLink>

      <p class="sidebar-label">MENU</p>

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
          <span>♻</span> Trade-In Requests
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

    <!-- MAIN -->
    <section class="admin-main">
      <header class="admin-topbar">
        <h1>Trade-In Management</h1>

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
            <h2>Trade-In Requests</h2>
            <p>Review customer items and manage exchange requests.</p>
          </div>

          <div class="management-heading-icon">♻</div>
        </section>

        <!-- STATISTICS -->
        <section class="management-stats">
          <div class="management-stat-card">
            <div>
              <span>Total Requests</span>
              <h3>{{ tradeIns.length }}</h3>
              <small>All submissions</small>
            </div>
            <div class="management-stat-icon">♻</div>
          </div>

          <div class="management-stat-card">
            <div>
              <span>Pending</span>
              <h3>{{ countStatus('Pending') }}</h3>
              <small>Waiting for review</small>
            </div>
            <div class="management-stat-icon pending-icon">◷</div>
          </div>

          <div class="management-stat-card">
            <div>
              <span>Approved</span>
              <h3>{{ countStatus('Approved') }}</h3>
              <small>Accepted requests</small>
            </div>
            <div class="management-stat-icon approved-icon">✓</div>
          </div>

          <div class="management-stat-card">
            <div>
              <span>Completed</span>
              <h3>{{ countStatus('Completed') }}</h3>
              <small>Finished exchanges</small>
            </div>
            <div class="management-stat-icon completed-icon">★</div>
          </div>
        </section>

        <!-- TABLE -->
        <section class="management-panel">
          <div class="management-panel-header">
            <div>
              <h3>All Trade-In Requests</h3>
              <p>View submitted items and manage request status.</p>
            </div>

            <span class="management-count">
              {{ tradeIns.length }} Requests
            </span>
          </div>

          <div
            v-if="tradeIns.length"
            class="management-table-wrapper"
          >
            <table class="management-table tradein-table">
              <thead>
                <tr>
                  <th>Customer</th>
                  <th>Item Submitted</th>
                  <th>Condition</th>
                  <th>Desired Item</th>
                  <th>Date</th>
                  <th>Status</th>
                </tr>
              </thead>

              <tbody>
                <tr
                  v-for="(request, index) in tradeIns"
                  :key="request.id || `${request.customerEmail}-${index}`"
                >
                  <td>
                    <div class="management-customer">
                      <div class="customer-initial">
                        {{ (request.customerName || 'C').charAt(0).toUpperCase() }}
                      </div>

                      <div>
                        <strong>{{ request.customerName || 'Customer' }}</strong>
                        <small>{{ request.customerEmail || '-' }}</small>
                      </div>
                    </div>
                  </td>

                  <td>
                    <div class="tradein-item">
                      <img
                        v-if="request.image"
                        :src="request.image"
                        :alt="request.itemName"
                      />

                      <div
                        v-else
                        class="tradein-image-placeholder"
                      >
                        ♻
                      </div>

                      <div class="tradein-item-info">
                        <strong>{{ request.itemName || '-' }}</strong>
                        <small>{{ request.category || '-' }}</small>
                        <small v-if="request.description">
                          {{ request.description }}
                        </small>
                      </div>
                    </div>
                  </td>

                  <td>
                    <span class="tradein-condition">
                      {{ request.condition || '-' }}
                    </span>
                  </td>

                  <td>
                    <span class="desired-item">
                      {{ request.desiredItem || '-' }}
                    </span>
                  </td>

                  <td>
                    <span class="management-date">
                      {{ formatDate(request.date) }}
                    </span>
                  </td>

                  <!-- ONE STATUS COLUMN -->
                  <td>
                    <select
                      class="management-select"
                      :value="request.status || 'Pending'"
                      @change="updateStatus(index, $event.target.value)"
                    >
                      <option value="Pending">Pending</option>
                      <option value="Reviewed">Reviewed</option>
                      <option value="Approved">Approved</option>
                      <option value="Completed">Completed</option>
                      <option value="Rejected">Rejected</option>
                    </select>
                  </td>
                </tr>
              </tbody>
            </table>
          </div>

          <!-- EMPTY STATE -->
          <div v-else class="management-empty">
            <div>♻</div>
            <h3>No Trade-In Requests Yet</h3>
            <p>Customer trade-in submissions will appear here.</p>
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

const tradeIns = ref([])

const currentDate = new Date().toLocaleDateString('en-US', {
  weekday: 'short',
  day: 'numeric',
  month: 'short',
  year: 'numeric'
})

// Load trade-in data
function loadTradeIns() {
  tradeIns.value = JSON.parse(
    localStorage.getItem('kostkit-tradeins') || '[]'
  )
}

// Update existing data status only
function updateStatus(index, newStatus) {
  if (!tradeIns.value[index]) return

  tradeIns.value[index].status = newStatus

  localStorage.setItem(
    'kostkit-tradeins',
    JSON.stringify(tradeIns.value)
  )
}

// Count requests by status
function countStatus(status) {
  return tradeIns.value.filter(
    request => (request.status || 'Pending') === status
  ).length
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

onMounted(loadTradeIns)
</script>
