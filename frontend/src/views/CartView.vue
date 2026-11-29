
<template>
  <main class="cart-page">
    <section class="cart-header">
      <p class="eyebrow">YOUR SHOPPING BAG</p>
      <h1>Shopping Cart</h1>
      <p>Review your essentials before checkout.</p>
    </section>

    <section class="cart-content" v-if="cartStore.items.length > 0">
      <div class="cart-items">
        <article
          v-for="item in cartStore.items"
          :key="item.id"
          class="cart-item"
        >
          <img :src="item.image" :alt="item.name" />

          <div class="cart-item-info">
            <span class="product-tag">{{ item.condition }}</span>
            <h3>{{ item.name }}</h3>
            <p>Rp{{ item.price.toLocaleString('id-ID') }}</p>

            <div class="cart-quantity">
              <button
                @click="cartStore.updateQuantity(item.id, item.quantity - 1)"
                :disabled="item.quantity <= 1"
              >−</button>

              <span>{{ item.quantity }}</span>

              <button
                @click="cartStore.updateQuantity(item.id, item.quantity + 1)"
                :disabled="item.quantity >= item.stock"
              >+</button>
            </div>
          </div>

          <div class="cart-item-actions">
            <strong>
              Rp{{ (item.price * item.quantity).toLocaleString('id-ID') }}
            </strong>

            <button
              class="remove-btn"
              @click="cartStore.removeItem(item.id)"
            >
              Remove
            </button>
          </div>
        </article>
      </div>

      <aside class="cart-summary">
        <h2>Order Summary</h2>

        <div class="summary-row">
          <span>Total Items</span>
          <span>{{ cartStore.totalItems }}</span>
        </div>

        <div class="summary-row">
          <span>Subtotal</span>
          <strong>
            Rp{{ cartStore.totalPrice.toLocaleString('id-ID') }}
          </strong>
        </div>

        <div class="summary-divider"></div>

        <div class="summary-row total-row">
          <strong>Total</strong>
          <strong>
            Rp{{ cartStore.totalPrice.toLocaleString('id-ID') }}
          </strong>
        </div>

        <RouterLink to="/checkout" class="checkout-btn">
          Proceed to Checkout
        </RouterLink>

        <RouterLink to="/products" class="continue-shopping">
          Continue Shopping
        </RouterLink>
      </aside>
    </section>

    <section v-else class="empty-cart">
      <div class="empty-icon">🛒</div>
      <h2>Your cart is empty</h2>
      <p>Looks like you haven't added anything yet.</p>
      <RouterLink to="/products" class="checkout-btn">
        Explore Products
      </RouterLink>
    </section>
  </main>
</template>

<script setup>
import { RouterLink } from 'vue-router'
import { useCartStore } from '../stores/cart'

const cartStore = useCartStore()
</script>
