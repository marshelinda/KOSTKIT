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
              <span>Total Products</span>
              <h3>{{ products.length }}</h3>
              <small>All store products</small>
            </div>
            <div class="management-stat-icon">📦</div>
          </div>

          <div class="management-stat-card">
            <div>
              <span>In Stock</span>
              <h3>{{ inStockCount }}</h3>
              <small>Available in store</small>
            </div>
            <div class="management-stat-icon approved-icon">✓</div>
          </div>

          <div class="management-stat-card">
            <div>
              <span>Out of Stock</span>
              <h3>{{ products.length - inStockCount }}</h3>
              <small>Need restocking</small>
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
                <select v-model="form.categoryId" required>
                  <option value="" disabled>Select category</option>
                  <option
                    v-for="category in categories"
                    :key="category.id"
                    :value="category.id"
                  >
                    {{ category.name }}
                  </option>
                </select>
              </label>

              <label>
                Condition
                <select v-model="form.condition" required>
                  <option>New</option>
                  <option>Pre-loved</option>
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

              <label>
                Image URL
                <input v-model="form.imageUrl" type="text" placeholder="https://..." />
              </label>

              <label>
                Description
                <input v-model="form.description" type="text" placeholder="Short product description" />
              </label>
            </div>

            <div class="product-management-actions">
              <button type="submit" class="management-submit-btn" :disabled="saving">
                {{ saving ? 'Saving...' : editingId ? 'Save Changes' : 'Add Product' }}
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

          <div v-if="loading" class="management-empty">
            <h3>Loading products...</h3>
          </div>

          <div v-else-if="products.length" class="management-table-wrapper">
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
                      <div class="product-table-icon">
                        <img
                          v-if="product.image"
                          :src="product.image"
                          :alt="product.name"
                          style="width: 100%; height: 100%; object-fit: cover; border-radius: inherit"
                        />
                        <span v-else>📦</span>
                      </div>
                      <strong>{{ product.name }}</strong>
                    </div>
                  </td>

                  <td>{{ product.category }}</td>
                  <td>{{ formatPrice(product.price) }}</td>
                  <td>{{ product.stock }} units</td>

                  <td>
                    <span
                      class="order-status"
                      :class="product.stock > 0 ? 'completed' : 'cancelled'"
                    >
                      {{ product.stock > 0 ? 'In Stock' : 'Out of Stock' }}
                    </span>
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
import { api } from '../api'

const router = useRouter()
const authStore = useAuthStore()

const products = ref([])
const categories = ref([])
const editingId = ref(null)
const loading = ref(true)
const saving = ref(false)
const errorMessage = ref('')

const emptyForm = () => ({
  name: '',
  categoryId: '',
  condition: 'New',
  price: '',
  stock: '',
  imageUrl: '',
  description: ''
})

const form = ref(emptyForm())

const currentDate = new Date().toLocaleDateString('en-US', {
  weekday: 'short',
  day: 'numeric',
  month: 'short',
  year: 'numeric'
})

const totalStock = computed(() =>
  products.value.reduce((total, product) => total + Number(product.stock || 0), 0)
)

const inStockCount = computed(() =>
  products.value.filter(product => product.stock > 0).length
)

async function loadData() {
  errorMessage.value = ''

  try {
    const [productList, categoryList] = await Promise.all([
      api.getProducts(),
      api.getCategories()
    ])
    products.value = productList
    categories.value = categoryList
  } catch (error) {
    errorMessage.value = 'Gagal memuat produk: ' + error.message
  } finally {
    loading.value = false
  }
}

async function saveProduct() {
  errorMessage.value = ''
  saving.value = true

  const payload = {
    name: form.value.name,
    description: form.value.description || null,
    price: Number(form.value.price),
    stock: Number(form.value.stock),
    image_url: form.value.imageUrl || null,
    condition: form.value.condition,
    category_id: Number(form.value.categoryId)
  }

  try {
    if (editingId.value) {
      await api.updateProduct(editingId.value, payload)
    } else {
      await api.createProduct(payload)
    }

    resetForm()
    await loadData()
  } catch (error) {
    errorMessage.value = error.message
  } finally {
    saving.value = false
  }
}

function editProduct(product) {
  editingId.value = product.id

  form.value = {
    name: product.name,
    categoryId: product.categoryId,
    condition: product.condition,
    price: product.price,
    stock: product.stock,
    imageUrl: product.image || '',
    description: product.description || ''
  }

  window.scrollTo({ top: 0, behavior: 'smooth' })
}

async function deleteProduct(id) {
  if (!confirm('Are you sure you want to delete this product?')) return

  errorMessage.value = ''

  try {
    await api.deleteProduct(id)
    if (editingId.value === id) resetForm()
    await loadData()
  } catch (error) {
    errorMessage.value = error.message
  }
}

function resetForm() {
  editingId.value = null
  form.value = emptyForm()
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

onMounted(loadData)
</script>