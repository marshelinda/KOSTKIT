
<template>
  <main class="rental-page">

    <!-- HERO SECTION -->
    <section class="rental-hero">
      <div class="rental-hero-content">
        <p class="eyebrow">KOSTKIT RENTAL SERVICE</p>
        <h1>Use What You Need, <span>When You Need.</span></h1>
        <p>
          Rent practical essentials for your boarding life.
          Save more space, spend smarter, and enjoy more flexibility.
        </p>
        <button @click="scrollToCatalog">
          Explore Rental Items
        </button>
      </div>
    </section>

    <!-- BENEFITS -->
    <section class="rental-benefits">
      <div class="rental-benefit">
        <span>♻</span>
        <div>
          <h3>More Sustainable</h3>
          <p>Reuse items instead of buying new ones.</p>
        </div>
      </div>

      <div class="rental-benefit">
        <span>₨</span>
        <div>
          <h3>Budget Friendly</h3>
          <p>Pay only for the time you need.</p>
        </div>
      </div>

      <div class="rental-benefit">
        <span>⌂</span>
        <div>
          <h3>Space Saving</h3>
          <p>Perfect for temporary boarding needs.</p>
        </div>
      </div>
    </section>

    <!-- RENTAL CATALOG -->
    <section class="rental-catalog" id="rental-catalog">

      <div class="rental-section-heading">
        <div>
          <p class="eyebrow">FIND YOUR ESSENTIALS</p>
          <h2>Available for Rent</h2>
          <p>Choose the items you need for your boarding life.</p>
        </div>
      </div>

      <!-- CATEGORY FILTER -->
      <div class="rental-filters">
        <button
          v-for="category in categories"
          :key="category"
          :class="{ active: activeCategory === category }"
          @click="activeCategory = category"
        >
          {{ category }}
        </button>
      </div>

      <!-- PRODUCT GRID -->
      <div class="rental-grid">

        <article
          v-for="item in filteredItems"
          :key="item.id"
          class="rental-card"
        >
          <div class="rental-card-image">
            <span>{{ item.icon }}</span>
            <span class="rental-available">Available</span>
          </div>

          <div class="rental-card-info">
            <p class="rental-category">{{ item.category }}</p>
            <h3>{{ item.name }}</h3>
            <p class="rental-description">{{ item.description }}</p>

            <div class="rental-card-bottom">
              <div>
                <strong>
                  Rp{{ item.price.toLocaleString('id-ID') }}
                </strong>
                <span>/ day</span>
              </div>

              <button @click="selectItem(item)">
                Rent Now
              </button>
            </div>
          </div>
        </article>

      </div>

      <div v-if="filteredItems.length === 0" class="rental-no-results">
        No rental items found in this category.
      </div>

    </section>

    <!-- RENTAL BOOKING FORM -->
    <section
      v-if="selectedItem"
      id="rental-booking"
      class="rental-booking-section"
    >
      <div class="rental-booking-container">

        <div class="rental-section-heading">
          <p class="eyebrow">BOOK YOUR RENTAL</p>
          <h2>Rental Details</h2>
          <p>Complete the form to continue your rental request.</p>
        </div>

        <div class="rental-booking-card">

          <!-- SELECTED ITEM -->
          <div class="selected-rental-item">
            <div class="selected-rental-icon">
              {{ selectedItem.icon }}
            </div>

            <div>
              <p class="rental-category">SELECTED ITEM</p>
              <h3>{{ selectedItem.name }}</h3>
              <strong>
                Rp{{ selectedItem.price.toLocaleString('id-ID') }} / day
              </strong>
            </div>

            <button
              type="button"
              class="change-rental-btn"
              @click="selectedItem = null"
            >
              Change
            </button>
          </div>

          <form @submit.prevent="submitRental">

            <div class="rental-date-fields">
              <div class="form-group">
                <label>Start Date</label>
                <input
                  v-model="startDate"
                  type="date"
                  :min="today"
                  required
                />
              </div>

              <div class="form-group">
                <label>End Date</label>
                <input
                  v-model="endDate"
                  type="date"
                  :min="startDate || today"
                  required
                />
              </div>
            </div>

            <!-- RENTAL SUMMARY -->
            <div class="rental-summary">
              <h3>Rental Summary</h3>

              <div>
                <span>Rental Duration</span>
                <strong>{{ rentalDays }} days</strong>
              </div>

              <div>
                <span>Price per Day</span>
                <strong>
                  Rp{{ selectedItem.price.toLocaleString('id-ID') }}
                </strong>
              </div>

              <div class="rental-total">
                <span>Total Rental Cost</span>
                <strong>
                  Rp{{ rentalTotal.toLocaleString('id-ID') }}
                </strong>
              </div>
            </div>

            <p v-if="errorMessage" class="rental-error">
              {{ errorMessage }}
            </p>

            <button
              type="submit"
              class="rental-submit-btn"
              :disabled="!startDate || !endDate || rentalDays < 1"
            >
              Submit Rental Request
            </button>

          </form>
        </div>
      </div>
    </section>

  </main>
</template>

<script setup>
// Vue
import { ref, computed } from 'vue'

// Rental Categories
const categories = [
  'All',
  'Furniture',
  'Electronics',
  'Kitchen',
  'Room Essentials'
]

const activeCategory = ref('All')

// Sample Rental Products
const rentalItems = ref([
  {
    id: 1,
    name: 'Study Desk',
    category: 'Furniture',
    description: 'A practical desk for studying and working.',
    price: 15000,
    icon: '🪑'
  },
  {
    id: 2,
    name: 'Standing Fan',
    category: 'Electronics',
    description: 'Keep your room cool and comfortable.',
    price: 10000,
    icon: '🌀'
  },
  {
    id: 3,
    name: 'Rice Cooker',
    category: 'Kitchen',
    description: 'A compact cooker for everyday meals.',
    price: 12000,
    icon: '🍚'
  },
  {
    id: 4,
    name: 'Study Lamp',
    category: 'Room Essentials',
    description: 'A simple lamp for late-night studying.',
    price: 5000,
    icon: '💡'
  },
  {
    id: 5,
    name: 'Bookshelf',
    category: 'Furniture',
    description: 'Keep your books and essentials organized.',
    price: 10000,
    icon: '📚'
  },
  {
    id: 6,
    name: 'Electric Kettle',
    category: 'Kitchen',
    description: 'Convenient for making hot drinks.',
    price: 8000,
    icon: '🫖'
  }
])

// Filter Products
const filteredItems = computed(() => {
  if (activeCategory.value === 'All') {
    return rentalItems.value
  }

  return rentalItems.value.filter(
    item => item.category === activeCategory.value
  )
})

// Selected Rental
const selectedItem = ref(null)

function selectItem(item) {
  selectedItem.value = item
  startDate.value = ''
  endDate.value = ''

  setTimeout(() => {
    document.getElementById('rental-booking')
      ?.scrollIntoView({ behavior: 'smooth' })
  }, 100)
}

// Rental Dates
const startDate = ref('')
const endDate = ref('')
const errorMessage = ref('')

// Local Date Helper
function getLocalDateString(date) {
  const year = date.getFullYear()
  const month = String(date.getMonth() + 1).padStart(2, '0')
  const day = String(date.getDate()).padStart(2, '0')

  return `${year}-${month}-${day}`
}

const today = getLocalDateString(new Date())

// Rental Duration
const rentalDays = computed(() => {
  if (!startDate.value || !endDate.value) return 0

  const start = new Date(`${startDate.value}T00:00:00`)
  const end = new Date(`${endDate.value}T00:00:00`)

  const difference = end - start

  if (difference < 0) return 0

  // Minimum one rental day
  return Math.max(1, Math.ceil(difference / (1000 * 60 * 60 * 24)))
})

// Total Rental Cost
const rentalTotal = computed(() => {
  if (!selectedItem.value) return 0

  return selectedItem.value.price * rentalDays.value
})

// Scroll to Catalog
function scrollToCatalog() {
  document.getElementById('rental-catalog')
    ?.scrollIntoView({ behavior: 'smooth' })
}

// Submit Rental
function submitRental() {
  errorMessage.value = ''

  const user = JSON.parse(
    localStorage.getItem('kostkit-user') || 'null'
  )

  if (!user || user.role !== 'customer') {
    errorMessage.value = 'Please log in as a customer first.'
    return
  }

  if (!selectedItem.value || rentalDays.value < 1) {
    errorMessage.value = 'Please select a valid rental period.'
    return
  }

  const rentals = JSON.parse(
    localStorage.getItem('kostkit-rentals') || '[]'
  )

  const newRental = {
    id: Date.now(),
    customerName: user.name,
    customerEmail: user.email,
    itemId: selectedItem.value.id,
    itemName: selectedItem.value.name,
    pricePerDay: selectedItem.value.price,
    startDate: startDate.value,
    endDate: endDate.value,
    duration: rentalDays.value,
    total: rentalTotal.value,
    status: 'Pending',
    date: today
  }

  rentals.push(newRental)

  localStorage.setItem(
    'kostkit-rentals',
    JSON.stringify(rentals)
  )

  alert('Your rental request has been submitted!')

  selectedItem.value = null
  startDate.value = ''
  endDate.value = ''
}
</script>
