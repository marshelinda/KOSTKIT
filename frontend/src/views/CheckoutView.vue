<template>
  <main class="checkout-page">
    <section class="checkout-header">
      <p class="eyebrow">ALMOST THERE</p>
      <h1>Checkout</h1>
      <p>Complete your order and get your essentials ready.</p>
    </section>

    <section v-if="cartStore.items.length > 0" class="checkout-content">
      <form class="checkout-form" @submit.prevent="placeOrder">
        <div class="checkout-section">
          <h2>Shipping Information</h2>

          <label>Full Name</label>
          <input v-model="form.fullName" type="text" placeholder="Enter your full name" required />

          <label>Phone Number</label>
          <input v-model="form.phone" type="tel" placeholder="08xxxxxxxxxx" required />

          <label>Full Address</label>
          <textarea
            v-model="form.address"
            placeholder="Enter your complete boarding house address"
            rows="4"
            required
          ></textarea>

          <label>Delivery Notes (Optional)</label>
          <textarea
            v-model="form.notes"
            placeholder="Additional delivery instructions"
            rows="2"
          ></textarea>
        </div>

        <div class="checkout-section">
          <h2>Payment Method</h2>

          <label class="payment-option">
            <input
              type="radio"
              v-model="form.paymentMethod"
              value="Bank Transfer (Simulation)"
            />
            <span>
              <strong>Bank Transfer</strong>
              <small>Simulated payment for assignment purposes</small>
            </span>
          </label>

          <label class="payment-option">
            <input
              type="radio"
              v-model="form.paymentMethod"
              value="Cash on Delivery (Simulation)"
            />
            <span>
              <strong>Cash on Delivery</strong>
              <small>Simulated payment status</small>
            </span>
          </label>
        </div>

        <p
          v-if="errorMessage"
          style="color: #b3261e; font-size: 14px; margin-bottom: 12px"
        >
          {{ errorMessage }}
        </p>

        <button type="submit" class="place-order-btn" :disabled="loading">
          {{ loading ? 'Processing...' : 'Place Order' }}
        </button>
      </form>

      <aside class="checkout-summary">
        <h2>Order Summary</h2>

        <div
          v-for="item in cartStore.items"
          :key="item.id"
          class="checkout-product"
        >
          <img :src="item.image" :alt="item.name" />

          <div>
            <h3>{{ item.name }}</h3>
            <p>{{ item.quantity }} × Rp{{ item.price.toLocaleString('id-ID') }}</p>
          </div>
        </div>

        <div class="summary-divider"></div>

        <div class="summary-row">
          <span>Total Items</span>
          <span>{{ cartStore.totalItems }}</span>
        </div>

        <div class="summary-row">
          <span>Subtotal</span>
          <strong>Rp{{ cartStore.totalPrice.toLocaleString('id-ID') }}</strong>
        </div>

        <div class="summary-row">
          <span>Shipping</span>
          <span>Free</span>
        </div>

        <div class="summary-divider"></div>

        <div class="summary-row total-row">
          <strong>Total Payment</strong>
          <strong>Rp{{ cartStore.totalPrice.toLocaleString('id-ID') }}</strong>
        </div>
      </aside>
    </section>

    <section v-else-if="!orderResult" class="empty-cart">
      <h2>Your cart is empty</h2>
      <p>Add some products before proceeding to checkout.</p>
      <RouterLink to="/products" class="checkout-btn">
        Explore Products
      </RouterLink>
    </section>

    <section v-if="orderResult" class="order-success">
      <div class="success-icon">✓</div>
      <h2>Order Placed Successfully!</h2>
      <p>Your KOSTKIT order has been created.</p>
      <p>Order ID: <strong>{{ orderResult.id }}</strong></p>
      <p>Payment Status: <strong>{{ orderResult.paymentStatus }}</strong></p>
      <RouterLink to="/orders" class="checkout-btn">
        View My Orders
      </RouterLink>
    </section>
  </main>
</template>

<script setup>
import { reactive, ref, onMounted } from 'vue'
import { RouterLink, useRouter } from 'vue-router'
import { useCartStore } from '../stores/cart'
import { useAuthStore } from '../stores/auth'
import { api } from '../api'

const cartStore = useCartStore()
const authStore = useAuthStore()
const router = useRouter()

const orderResult = ref(null)
const errorMessage = ref('')
const loading = ref(false)

const form = reactive({
  fullName: authStore.user?.name || '',
  phone: '',
  address: '',
  notes: '',
  paymentMethod: 'Bank Transfer (Simulation)'
})

onMounted(() => {
  if (!authStore.isAuthenticated) {
    router.push({ path: '/login', query: { redirect: '/checkout' } })
  }
})

async function placeOrder() {
  if (cartStore.items.length === 0) return

  errorMessage.value = ''
  loading.value = true

  try {
    const address = [
      `${form.fullName} (${form.phone})`,
      form.address,
      form.notes ? `Catatan: ${form.notes}` : '',
      `Pembayaran: ${form.paymentMethod}`
    ]
      .filter(Boolean)
      .join('\n')

    let order = await api.createOrder({
      address,
      items: cartStore.items.map(item => ({
        product_id: item.id,
        quantity: item.quantity
      }))
    })

    // Simulasi: transfer bank langsung ditandai lunas
    if (form.paymentMethod.startsWith('Bank Transfer')) {
      order = await api.payOrder(order.id)
    }

    orderResult.value = {
      id: order.id,
      paymentStatus: order.payment_status
    }
    cartStore.clearCart()
  } catch (error) {
    errorMessage.value = error.message
  } finally {
    loading.value = false
  }
}
</script>