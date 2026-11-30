
<template>
  <main class="tradein-page">

    <!-- PAGE HEADER -->
    <section class="tradein-hero">
      <div>
        <p class="eyebrow">KOSTKIT SUSTAINABILITY</p>
        <h1>Give Your Items a <span>Second Life.</span></h1>
        <p>
          Exchange your unused items for something more useful.
          Make your boarding life smarter and more sustainable.
        </p>
        <button @click="scrollToForm">
          Start Trading
        </button>
      </div>
    </section>

    <!-- HOW IT WORKS -->
    <section class="tradein-info">
      <div class="section-heading">
        <p class="eyebrow">HOW IT WORKS</p>
        <h2>How Trade-In Works</h2>
        <p>Three simple steps to exchange your items.</p>
      </div>

      <div class="tradein-steps">
        <div class="tradein-step">
          <span>01</span>
          <h3>Submit Your Item</h3>
          <p>Tell us about the item you want to exchange.</p>
        </div>

        <div class="tradein-step">
          <span>02</span>
          <h3>Wait for Review</h3>
          <p>Our admin will review your item's condition.</p>
        </div>

        <div class="tradein-step">
          <span>03</span>
          <h3>Get Your Exchange</h3>
          <p>Once approved, continue with your exchange.</p>
        </div>
      </div>
    </section>

    <!-- TRADE IN FORM -->
    <section class="tradein-form-section" id="tradein-form">
      <div class="section-heading">
        <p class="eyebrow">START YOUR EXCHANGE</p>
        <h2>Submit Your Item</h2>
        <p>Fill in the details of the item you want to trade.</p>
      </div>

      <form class="tradein-form" @submit.prevent="submitTradeIn">

        <div class="form-group">
          <label>Item Name</label>
          <input
            v-model="form.itemName"
            type="text"
            placeholder="e.g. Study Table"
            required
          />
        </div>

        <div class="form-group">
          <label>Category</label>
          <select v-model="form.category" required>
            <option value="" disabled>Select category</option>
            <option>Furniture</option>
            <option>Electronics</option>
            <option>Kitchen Supplies</option>
            <option>Storage</option>
            <option>Room Essentials</option>
            <option>Others</option>
          </select>
        </div>

        <div class="form-group">
          <label>Item Condition</label>
          <select v-model="form.condition" required>
            <option value="" disabled>Select condition</option>
            <option>Like New</option>
            <option>Good</option>
            <option>Fair</option>
          </select>
        </div>

        <div class="form-group">
          <label>Item Description</label>
          <textarea
            v-model="form.description"
            placeholder="Describe your item's condition and details..."
            rows="4"
            required
          ></textarea>
        </div>

        <div class="form-group">
          <label>Item Photo</label>
          <input
            type="file"
            accept="image/*"
            @change="handleImage"
            required
          />
          <p class="form-hint">
            Upload a clear photo of your item.
          </p>
        </div>

        <div class="form-group">
          <label>What Item Do You Want?</label>
          <input
            v-model="form.desiredItem"
            type="text"
            placeholder="e.g. Bookshelf"
            required
          />
        </div>

        <button type="submit" class="tradein-submit">
          Submit Trade-In Request
        </button>

      </form>
    </section>

  </main>
</template>

<script setup>
// Vue
import { reactive } from 'vue'

// Trade-In Form Data
const form = reactive({
  itemName: '',
  category: '',
  condition: '',
  description: '',
  desiredItem: '',
  image: ''
})

// Scroll to Form
function scrollToForm() {
  document.getElementById('tradein-form')
    ?.scrollIntoView({ behavior: 'smooth' })
}

// Handle Image Upload
function handleImage(event) {
  const file = event.target.files[0]

  if (!file) return

  const reader = new FileReader()

  reader.onload = () => {
    form.image = reader.result
  }

  reader.readAsDataURL(file)
}

// Submit Trade-In
function submitTradeIn() {
  const user = JSON.parse(
    localStorage.getItem('kostkit-user')
  )

  const requests = JSON.parse(
    localStorage.getItem('kostkit-tradeins') || '[]'
  )

  const newRequest = {
    id: Date.now(),
    customerName: user?.name || 'Guest',
    customerEmail: user?.email || '',
    itemName: form.itemName,
    category: form.category,
    condition: form.condition,
    description: form.description,
    desiredItem: form.desiredItem,
    image: form.image,
    status: 'Pending',
    date: new Date().toLocaleDateString('id-ID')
  }

  requests.push(newRequest)

  localStorage.setItem(
    'kostkit-tradeins',
    JSON.stringify(requests)
  )

  alert('Your Trade-In request has been submitted!')

  // Reset Form
  Object.keys(form).forEach(key => {
    form[key] = ''
  })
}
</script>
