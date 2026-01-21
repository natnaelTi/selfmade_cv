<script setup>
import { onMounted, onUnmounted } from 'vue'

const props = defineProps({
  artist: { type: Object, required: true }
})

const emit = defineEmits(['close'])

function handleOverlayClick(e) {
  if (e.target === e.currentTarget) {
    emit('close')
  }
}

function handleKeydown(e) {
  if (e.key === 'Escape') {
    emit('close')
  }
}

onMounted(() => {
  document.addEventListener('keydown', handleKeydown)
})

onUnmounted(() => {
  document.removeEventListener('keydown', handleKeydown)
})
</script>

<template>
  <div 
    class="fixed inset-0 z-50 flex items-center justify-center p-4"
    style="background-color: rgba(0, 0, 0, 0.8); backdrop-filter: blur(8px);"
    @click="handleOverlayClick"
  >
    <div 
      class="w-full max-w-2xl max-h-[90vh] overflow-y-auto rounded-xl"
      style="background-color: var(--bg-elevated); border: 1px solid var(--border-color);"
    >
      <!-- Header with Profile Picture -->
      <div class="relative p-6 pb-4">
        <!-- Close Button -->
        <button
          @click.stop="$emit('close')"
          class="absolute top-4 right-4 p-2 rounded-lg transition-colors"
          style="background-color: var(--bg-tertiary); color: var(--text-secondary);"
        >
          <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M6 18L18 6M6 6l12 12" />
          </svg>
        </button>
        
        <div class="flex items-start gap-5">
          <!-- Artist Photo -->
          <div class="flex-shrink-0">
            <img 
              v-if="artist.profile_picture"
              :src="artist.profile_picture"
              :alt="artist.name"
              class="w-24 h-24 rounded-full object-cover"
              style="border: 3px solid var(--border-color);"
            />
            <div 
              v-else
              class="w-24 h-24 rounded-full flex items-center justify-center text-3xl font-bold"
              style="background-color: var(--bg-tertiary); color: var(--text-muted);"
            >
              {{ artist.first_name?.charAt(0) || '?' }}
            </div>
          </div>
          
          <!-- Artist Name & Location -->
          <div class="flex-1 pt-2">
            <h2 class="text-2xl font-bold mb-1" style="font-family: var(--font-heading); color: var(--text-primary);">
              {{ artist.name }}
            </h2>
            <div class="flex flex-wrap items-center gap-3 text-sm" style="color: var(--text-muted);">
              <span v-if="artist.country" class="flex items-center gap-1">
                <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                  <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M17.657 16.657L13.414 20.9a1.998 1.998 0 01-2.827 0l-4.244-4.243a8 8 0 1111.314 0z" />
                  <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M15 11a3 3 0 11-6 0 3 3 0 016 0z" />
                </svg>
                {{ artist.country }}
              </span>
              <span v-if="artist.show_studio_location && artist.studio_location" class="flex items-center gap-1">
                <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                  <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M19 21V5a2 2 0 00-2-2H7a2 2 0 00-2 2v16m14 0h2m-2 0h-5m-9 0H3m2 0h5M9 7h1m-1 4h1m4-4h1m-1 4h1m-5 10v-5a1 1 0 011-1h2a1 1 0 011 1v5m-4 0h4" />
                </svg>
                Studio: {{ artist.studio_location }}
              </span>
            </div>
          </div>
        </div>
      </div>
      
      <!-- Bio Section -->
      <div class="px-6 pb-4">
        <h3 class="text-xs font-semibold uppercase tracking-wider mb-3" style="color: var(--text-muted);">
          Biography
        </h3>
        <div 
          v-if="artist.bio" 
          class="prose prose-sm max-w-none leading-relaxed"
          style="color: var(--text-secondary);"
          v-html="artist.bio"
        ></div>
        <p v-else class="text-sm" style="color: var(--text-muted);">No biography available.</p>
      </div>
      
      <!-- Contact Section -->
      <div v-if="artist.email || artist.phone" class="px-6 pb-6 pt-2 border-t" style="border-color: var(--border-color);">
        <h3 class="text-xs font-semibold uppercase tracking-wider mb-3" style="color: var(--text-muted);">
          Contact & Studio Visits
        </h3>
        <div class="flex flex-wrap items-center gap-3">
          <a 
            v-if="artist.email"
            :href="`mailto:${artist.email}?subject=Studio Visit Inquiry`"
            class="inline-flex items-center gap-2 text-sm px-4 py-2 rounded-lg transition-colors"
            style="background-color: var(--bg-tertiary); color: var(--text-primary);"
          >
            <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M3 8l7.89 5.26a2 2 0 002.22 0L21 8M5 19h14a2 2 0 002-2V7a2 2 0 00-2-2H5a2 2 0 00-2 2v10a2 2 0 002 2z" />
            </svg>
            {{ artist.email }}
          </a>
          <a 
            v-if="artist.phone"
            :href="`tel:${artist.phone}`"
            class="inline-flex items-center gap-2 text-sm px-4 py-2 rounded-lg transition-colors"
            style="background-color: var(--bg-tertiary); color: var(--text-primary);"
          >
            <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M3 5a2 2 0 012-2h3.28a1 1 0 01.948.684l1.498 4.493a1 1 0 01-.502 1.21l-2.257 1.13a11.042 11.042 0 005.516 5.516l1.13-2.257a1 1 0 011.21-.502l4.493 1.498a1 1 0 01.684.949V19a2 2 0 01-2 2h-1C9.716 21 3 14.284 3 6V5z" />
            </svg>
            {{ artist.phone }}
          </a>
        </div>
      </div>
    </div>
  </div>
</template>
