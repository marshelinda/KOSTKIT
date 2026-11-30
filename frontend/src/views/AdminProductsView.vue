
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
        <h1>Product Management</h1>
        <div class="admin-topbar-right">
          <span class="admin-date">{{ currentDate }}</span>
          <div class="topbar-avatar">A</div>
        </div>
      </header>

      <div class="management-content">
        <section class="management-heading">
          <div>
            <p class="admin-eyebrow">STORE MANAGEMENT</p>
            <h2>Products</h2>
            <p>Manage your store products and inventory.</p>
          </div>
          <div class="management-heading-icon">📦</div>
        </section>

        <!-- STATISTICS -->
        <section class="management-stats">
          <div class="management-stat-card">
            <div>
              <span>Total Products</span>
              <h3>{{ products.length }}</h3>
              <small>All store products</small>
            </div>
            <div class="management-stat-icon">📦</div>
          </div>

          <div class="management-stat-card">
            <div>
              <span>Active Products</span>
              <h3>{{ countStatus('Active') }}</h3>
              <small>Available in store</small>
            </div>
            <div class="management-stat-icon approved-icon">✓</div>
          </div>

          <div class="management-stat-card">
            <div>
              <span>Inactive Products</span>
              <h3>{{ countStatus('Inactive') }}</h3>
              <small>Not available in store</small>
            </div>
            <div class="management-stat-icon pending-icon">◷</div>
          </div>

          <div class="management-stat-card">
            <div>
              <span>Total Stock</span>
              <h3>{{ totalStock }}</h3>
              <small>Units in inventory</small>
            </div>
            <div class="management-stat-icon completed-icon">▤</div>
          </div>
        </section>

        <!-- PRODUCT FORM -->
        <section class="management-panel">
          <div class="management-panel-header">
            <div>
              <h3>{{ editingId ? 'Edit Product' : 'Add New Product' }}</h3>
              <p>Enter product information below.</p>
            </div>
          </div>

          <form class="product-management-form" @submit.prevent="saveProduct">
            <div class="product-management-grid">
              <label>
                Product Name
                <input v-model="form.name" type="text" placeholder="Enter product name" required />
              </label>

              <label>
                Category
                <select v-model="form.category" required>
                  <option value="" disabled>Select category</option>
                  <option>Room Essentials</option>
                  <option>Kitchen & Dining</option>
                  <option>Cleaning Supplies</option>
                  <option>Storage</option>
                </select>
              </label>

              <label>
                Price (Rp)
                <input v-model.number="form.price" type="number" min="0" placeholder="Product price" required />
              </label>

              <label>
                Stock
                <input v-model.number="form.stock" type="number" min="0" placeholder="Available stock" required />
              </label>
            </div>

            <div class="product-management-actions">
              <button type="submit" class="management-submit-btn">
                {{ editingId ? 'Save Changes' : 'Add Product' }}
              </button>

              <button
                v-if="editingId"
                type="button"
                class="management-cancel-btn"
                @click="resetForm"
              >
                Cancel
              </button>
            </div>
          </form>
        </section>

        <!-- PRODUCT TABLE -->
        <section class="management-panel">
          <div class="management-panel-header">
            <div>
              <h3>All Products</h3>
              <p>Manage product information and availability.</p>
            </div>
            <span class="management-count">{{ products.length }} Products</span>
          </div>

          <div v-if="products.length" class="management-table-wrapper">
            <table class="management-table">
              <thead>
                <tr>
                  <th>Product</th>
                  <th>Category</th>
                  <th>Price</th>
                  <th>Stock</th>
                  <th>Status</th>
                  <th>Action</th>
                </tr>
              </thead>

              <tbody>
                <tr v-for="product in products" :key="product.id">
                  <td>
                    <div class="product-table-name">
                      <div class="product-table-icon">📦</div>
                      <strong>{{ product.name }}</strong>
                    </div>
                  </td>

                  <td>{{ product.category }}</td>
                  <td>{{ formatPrice(product.price) }}</td>
                  <td>{{ product.stock }} units</td>

                  <!-- ONE STATUS COLUMN -->
                  <td>
                    <select
                      class="management-select"
                      :value="product.status || 'Active'"
                      @change="updateStatus(product.id, $event.target.value)"
                    >
                      <option value="Active">Active</option>
                      <option value="Inactive">Inactive</option>
                    </select>
                  </td>

                  <td>
                    <div class="product-row-actions">
                      <button class="product-edit-btn" @click="editProduct(product)">
                        Edit
                      </button>
                      <button class="product-delete-btn" @click="deleteProduct(product.id)">
                        Delete
                      </button>
                    </div>
                  </td>
                </tr>
              </tbody>
            </table>
          </div>

          <div v-else class="management-empty">
            <div>📦</div>
            <h3>No Products Yet</h3>
            <p>Add your first product using the form above.</p>
          </div>
        </section>
      </div>

      <footer class="admin-footer">© 2026 KOSTKIT. Admin Dashboard.</footer>
    </section>
  </main>
</template>

<script setup>
import { ref, computed, onMounted } from 'vue'
import { RouterLink, useRouter } from 'vue-router'
import { useAuthStore } from '../stores/auth'

const router = useRouter()
const authStore = useAuthStore()

const products = ref([])
const editingId = ref(null)

const form = ref({
  name: '',
  category: '',
  price: '',
  stock: ''
})

const currentDate = new Date().toLocaleDateString('en-US', {
  weekday: 'short',
  day: 'numeric',
  month: 'short',
  year: 'numeric'
})

const totalStock = computed(() =>
  products.value.reduce((total, product) => total + Number(product.stock || 0), 0)
)

function loadProducts() {
  const saved = localStorage.getItem('kostkit-products')

  if (saved) {
    products.value = JSON.parse(saved)
  } else {
    products.value = [
      {
        id: 1,
        name: 'Foldable Study Table',
        category: 'Room Essentials',
        price: 150000,
        stock: 10,
        status: 'Active'
      },
      {
        id: 2,
        name: 'Storage Organizer',
        category: 'Storage',
        price: 75000,
        stock: 15,
        status: 'Active'
      },
      {
        id: 3,
        name: 'Kitchen Rack',
        category: 'Kitchen & Dining',
        price: 95000,
        stock: 8,
        status: 'Active'
      }
    ]

    saveProducts()
  }
}

function saveProducts() {
  localStorage.setItem('kostkit-products', JSON.stringify(products.value))
}

function saveProduct() {
  if (editingId.value) {
    const index = products.value.findIndex(
      product => product.id === editingId.value
    )

    if (index !== -1) {
      products.value[index] = {
        ...products.value[index],
        name: form.value.name,
        category: form.value.category,
        price: Number(form.value.price),
        stock: Number(form.value.stock)
      }
    }
  } else {
    products.value.push({
      id: Date.now(),
      name: form.value.name,
      category: form.value.category,
      price: Number(form.value.price),
      stock: Number(form.value.stock),
      status: 'Active'
    })
  }

  saveProducts()
  resetForm()
}

function editProduct(product) {
  editingId.value = product.id

  form.value = {
    name: product.name,
    category: product.category,
    price: product.price,
    stock: product.stock
  }

  window.scrollTo({ top: 0, behavior: 'smooth' })
}

function deleteProduct(id) {
  if (!confirm('Are you sure you want to delete this product?')) return

  products.value = products.value.filter(product => product.id !== id)
  saveProducts()

  if (editingId.value === id) resetForm()
}

function updateStatus(id, newStatus) {
  const product = products.value.find(item => item.id === id)
  if (!product) return

  product.status = newStatus
  saveProducts()
}

function countStatus(status) {
  return products.value.filter(
    product => (product.status || 'Active') === status
  ).length
}

function resetForm() {
  editingId.value = null
  form.value = {
    name: '',
    category: '',
    price: '',
    stock: ''
  }
}

function formatPrice(price) {
  return new Intl.NumberFormat('id-ID', {
    style: 'currency',
    currency: 'IDR',
    maximumFractionDigits: 0
  }).format(Number(price) || 0)
}

function handleLogout() {
  authStore.logout()
  router.push('/login')
}

onMounted(loadProducts)
</script>
