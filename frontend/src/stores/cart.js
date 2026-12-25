import { defineStore } from 'pinia'
import { ref, computed } from 'vue'

export const useCartStore = defineStore('cart', () => {
  const items = ref(
    JSON.parse(localStorage.getItem('kostkit-cart-v2') || '[]')
  )

  const totalItems = computed(() =>
    items.value.reduce((total, item) => total + item.quantity, 0)
  )

  const totalPrice = computed(() =>
    items.value.reduce(
      (total, item) => total + item.price * item.quantity,
      0
    )
  )

  function saveCart() {
    localStorage.setItem('kostkit-cart-v2', JSON.stringify(items.value))
  }

  function addItem(product, quantity = 1) {
    const existingItem = items.value.find(
      item => item.id === product.id
    )

    if (existingItem) {
      if (existingItem.quantity + quantity > product.stock) {
        return false
      }

      existingItem.quantity += quantity
    } else {
      if (quantity > product.stock) return false

      items.value.push({
        ...product,
        quantity
      })
    }

    saveCart()
    return true
  }

  function updateQuantity(id, quantity) {
    const item = items.value.find(item => item.id === id)

    if (!item || quantity < 1 || quantity > item.stock) return

    item.quantity = quantity
    saveCart()
  }

  function removeItem(id) {
    items.value = items.value.filter(item => item.id !== id)
    saveCart()
  }

  function clearCart() {
    items.value = []
    saveCart()
  }

  return {
    items,
    totalItems,
    totalPrice,
    addItem,
    updateQuantity,
    removeItem,
    clearCart
  }
})