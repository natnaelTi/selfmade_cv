<script setup>
import { ref, onMounted } from 'vue'
import { getHome } from '@/data/api'
import SocialIcon from './SocialIcon.vue'

const emit = defineEmits(['close'])

const data = ref(null)
const loading = ref(true)
const copied = ref(false)

onMounted(async () => {
  try {
    const response = await getHome()
    if (response.status === 'success') {
      data.value = response.data
    }
  } finally {
    loading.value = false
  }
})

function copyEmail() {
  if (!data.value?.email) return
  navigator.clipboard.writeText(data.value.email)
  copied.value = true
  setTimeout(() => {
    copied.value = false
  }, 2000)
}

function handleOverlayClick(e) {
  if (e.target === e.currentTarget) {
    emit('close')
  }
}
</script>

<template>
  <div 
    class="contact-overlay" 
    @click="handleOverlayClick"
    @keydown.escape="$emit('close')"
    tabindex="-1"
    ref="overlay"
  >
    <div class="contact-pane p-6">
      <div class="flex items-center justify-between mb-6">
        <h2 class="text-xl font-semibold" style="font-family: var(--font-heading)">Contact</h2>
        <button 
          @click="$emit('close')"
          class="p-2 rounded-lg hover:bg-[var(--bg-tertiary)] transition-colors"
          style="color: var(--text-secondary)"
        >
          <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M6 18L18 6M6 6l12 12" />
          </svg>
        </button>
      </div>

      <div v-if="loading" class="text-center py-4" style="color: var(--text-muted);">Loading...</div>
      
      <template v-else-if="data">
        <!-- Email Section -->
        <div class="flex flex-col sm:flex-row sm:items-center sm:justify-between gap-3 py-4 border-b" style="border-color: var(--border-color)">
          <div>
            <h3 class="text-sm font-medium mb-1" style="color: var(--text-muted)">Email</h3>
            <p class="text-sm sm:text-base break-all" style="color: var(--text-primary)">{{ data.email }}</p>
          </div>
          <div class="grid grid-cols-2 sm:flex gap-2 flex-shrink-0">
            <a 
              :href="`mailto:${data.email}`"
              class="btn btn-secondary justify-center text-sm"
            >
              <svg class="w-4 h-4 flex-shrink-0" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M3 8l7.89 5.26a2 2 0 002.22 0L21 8M5 19h14a2 2 0 002-2V7a2 2 0 00-2-2H5a2 2 0 00-2 2v10a2 2 0 002 2z" />
              </svg>
              Compose
            </a>
            <button 
              @click="copyEmail"
              class="btn btn-secondary justify-center text-sm"
            >
              <svg v-if="!copied" class="w-4 h-4 flex-shrink-0" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M8 16H6a2 2 0 01-2-2V6a2 2 0 012-2h8a2 2 0 012 2v2m-6 12h8a2 2 0 002-2v-8a2 2 0 00-2-2h-8a2 2 0 00-2 2v8a2 2 0 002 2z" />
              </svg>
              <svg v-else class="w-4 h-4 flex-shrink-0 text-green-500" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M5 13l4 4L19 7" />
              </svg>
              {{ copied ? 'Copied!' : 'Copy' }}
            </button>
          </div>
        </div>

        <!-- Book a Time Section -->
        <div v-if="data.calendly_url" class="py-4 border-b" style="border-color: var(--border-color)">
          <div class="flex flex-col sm:flex-row sm:items-center sm:justify-between gap-3">
            <div>
              <h3 class="text-sm font-medium mb-1" style="color: var(--text-muted)">Book a Time</h3>
              <p class="text-sm" style="color: var(--text-secondary)">Live conversations are always best</p>
            </div>
            <a 
              :href="data.calendly_url"
              target="_blank"
              class="btn btn-primary justify-center w-full sm:w-auto"
            >
              <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M8 7V3m8 4V3m-9 8h10M5 21h14a2 2 0 002-2V7a2 2 0 00-2-2H5a2 2 0 00-2 2v12a2 2 0 002 2z" />
              </svg>
              Book
            </a>
          </div>
        </div>

        <!-- Social Links Section (icon-only buttons) -->
        <div v-if="data.social_links?.length" class="py-4">
          <div class="flex items-center justify-between mb-3">
            <div>
              <h3 class="text-sm font-medium mb-1" style="color: var(--text-muted)">Stay in Touch</h3>
              <p class="text-sm" style="color: var(--text-secondary)">Connect with me online</p>
            </div>
          </div>
          <div class="flex flex-wrap justify-end gap-2">
            <a 
              v-for="link in data.social_links"
              :key="link.platform"
              :href="link.url"
              target="_blank"
              class="p-2.5 rounded-lg transition-colors hover:bg-[var(--bg-secondary)]"
              style="background-color: var(--bg-tertiary); color: var(--text-secondary);"
              :title="link.platform"
            >
              <SocialIcon :platform="link.platform" size="4" />
            </a>
          </div>
        </div>
      </template>
    </div>
  </div>
</template>
