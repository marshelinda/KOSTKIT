
import { createRouter, createWebHistory } from 'vue-router'

// Customer Views
import HomeView from '../views/HomeView.vue'
import ProductsView from '../views/ProductsView.vue'
import ProductDetailView from '../views/ProductDetailView.vue'
import CartView from '../views/CartView.vue'
import CheckoutView from '../views/CheckoutView.vue'
import OrdersView from '../views/OrdersView.vue'
import TradeInView from '../views/TradeInView.vue'
import RentalView from '../views/RentalView.vue'

// Authentication Views
import LoginView from '../views/LoginView.vue'
import RegisterView from '../views/RegisterView.vue'

// Admin Views
import AdminDashboardView from '../views/AdminDashboardView.vue'
import AdminProductsView from '../views/AdminProductsView.vue'
import AdminOrdersView from '../views/AdminOrdersView.vue'
import AdminRentalsView from '../views/AdminRentalsView.vue'
import AdminTradeInsView from '../views/AdminTradeInsView.vue'

// Authentication Store
import { useAuthStore } from '../stores/auth'

const routes = [
  // Public Pages
  {
    path: '/',
    name: 'home',
    component: HomeView
  },
  {
    path: '/products',
    name: 'products',
    component: ProductsView
  },
  {
    path: '/products/:id',
    name: 'product-detail',
    component: ProductDetailView
  },

  // Customer Pages
  {
    path: '/cart',
    name: 'cart',
    component: CartView,
    meta: { requiresAuth: true, role: 'customer' }
  },
  {
    path: '/checkout',
    name: 'checkout',
    component: CheckoutView,
    meta: { requiresAuth: true, role: 'customer' }
  },
  {
    path: '/orders',
    name: 'orders',
    component: OrdersView,
    meta: { requiresAuth: true, role: 'customer' }
  },
  {
  path: '/trade-in',
  name: 'trade-in',
  component: TradeInView,
  meta: { requiresAuth: true, role: 'customer' }
  },
  {
  path: '/rental',
  name: 'rental',
  component: RentalView,
  meta: { requiresAuth: true, role: 'customer' }
  },

  // Authentication Pages
  {
    path: '/login',
    name: 'login',
    component: LoginView
  },
  {
    path: '/register',
    name: 'register',
    component: RegisterView
  },

  // Admin Pages
  {
    path: '/admin',
    name: 'admin-dashboard',
    component: AdminDashboardView,
    meta: { requiresAuth: true, role: 'admin' }
  },
  {
    path: '/admin/products',
    name: 'admin-products',
    component: AdminProductsView,
    meta: { requiresAuth: true, role: 'admin' }
  },
  {
    path: '/admin/orders',
    name: 'admin-orders',
    component: AdminOrdersView,
    meta: { requiresAuth: true, role: 'admin' }
  },
  {
  path: '/admin/rentals',
  name: 'admin-rentals',
  component: AdminRentalsView,
  meta: { requiresAuth: true, role: 'admin' }
},

// Admin Trade-In Management
{
  path: '/admin/trade-ins',
  name: 'admin-trade-ins',
  component: AdminTradeInsView,
  meta: { requiresAuth: true, role: 'admin' }
},
]

const router = createRouter({
  history: createWebHistory(),
  routes
})

// Navigation Guard
router.beforeEach((to) => {
  const authStore = useAuthStore()

  // Check if login is required
  if (to.meta.requiresAuth && !authStore.isAuthenticated) {
    return {
      name: 'login',
      query: { redirect: to.fullPath }
    }
  }

  // Check user role
  if (to.meta.role && authStore.user?.role !== to.meta.role) {
    return authStore.user?.role === 'admin'
      ? '/admin'
      : '/'
  }

  return true
})

export default router
