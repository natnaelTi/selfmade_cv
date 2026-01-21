<script setup>
import { ref, onMounted, onUnmounted, computed } from 'vue'

const props = defineProps({
  exhibition: { type: Object, required: true }
})

const emit = defineEmits(['close'])

const carouselRef = ref(null)
const scrollPosition = ref(0)

function handleOverlayClick(e) {
  if (e.target === e.currentTarget) {
    emit('close')
  }
}

function formatDate(dateStr) {
  if (!dateStr) return ''
  return new Date(dateStr).toLocaleDateString('en-US', {
    month: 'long',
    day: 'numeric',
    year: 'numeric'
  })
}

function scrollCarousel(direction) {
  if (!carouselRef.value) return
  const scrollAmount = 300
  carouselRef.value.scrollBy({
    left: direction * scrollAmount,
    behavior: 'smooth'
  })
}

function handleCarouselScroll() {
  if (carouselRef.value) {
    scrollPosition.value = carouselRef.value.scrollLeft
  }
}

const canScrollLeft = computed(() => scrollPosition.value > 0)
const canScrollRight = computed(() => {
  if (!carouselRef.value) return false
  return scrollPosition.value < carouselRef.value.scrollWidth - carouselRef.value.clientWidth - 10
})

function preventContextMenu(e) {
  e.preventDefault()
  return false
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

// Split photos into two rows
const photosRow1 = computed(() => {
  if (!props.exhibition.photos) return []
  return props.exhibition.photos.filter((_, i) => i % 2 === 0)
})

const photosRow2 = computed(() => {
  if (!props.exhibition.photos) return []
  return props.exhibition.photos.filter((_, i) => i % 2 === 1)
})
</script>

<template>
  <div 
    class="fixed inset-0 z-50 flex items-center justify-center p-4"
    style="background-color: rgba(0, 0, 0, 0.8); backdrop-filter: blur(8px);"
    @click="handleOverlayClick"
  >
    <div 
      class="w-full max-w-4xl max-h-[90vh] overflow-y-auto rounded-xl"
      style="background-color: var(--bg-elevated); border: 1px solid var(--border-color);"
    >
      <!-- Header with Banner -->
      <div class="relative h-48 overflow-hidden rounded-t-xl">
        <img 
          :src="exhibition.banner"
          :alt="exhibition.title"
          class="w-full h-full object-cover"
          @contextmenu="preventContextMenu"
          draggable="false"
        />
        <div class="absolute inset-0 bg-gradient-to-t from-black/80 via-black/30 to-transparent">
          <div class="absolute bottom-0 left-0 right-0 p-5">
            <h2 class="text-2xl font-bold text-white mb-2">{{ exhibition.title }}</h2>
            <div class="flex items-center gap-4 text-sm text-white/80">
              <span class="flex items-center gap-1">
                <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                  <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M8 7V3m8 4V3m-9 8h10M5 21h14a2 2 0 002-2V7a2 2 0 00-2-2H5a2 2 0 00-2 2v12a2 2 0 002 2z" />
                </svg>
                {{ formatDate(exhibition.opening_date) }} - {{ formatDate(exhibition.closing_date) }}
              </span>
              <span v-if="exhibition.location || exhibition.gallery_name" class="flex items-center gap-1">
                <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                  <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M17.657 16.657L13.414 20.9a1.998 1.998 0 01-2.827 0l-4.244-4.243a8 8 0 1111.314 0z" />
                  <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M15 11a3 3 0 11-6 0 3 3 0 016 0z" />
                </svg>
                {{ exhibition.gallery_name }}{{ exhibition.location ? `, ${exhibition.location}` : '' }}
              </span>
            </div>
          </div>
        </div>
        
        <!-- Close Button -->
        <button
          @click.stop="$emit('close')"
          class="absolute top-4 right-4 p-2 rounded-lg transition-colors"
          style="background-color: rgba(0, 0, 0, 0.6); color: white;"
        >
          <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M6 18L18 6M6 6l12 12" />
          </svg>
        </button>
      </div>
      
      <div class="p-5 space-y-6">
        <!-- Curator's Statement -->
        <div v-if="exhibition.curators_statement">
          <h3 class="text-xs font-semibold uppercase tracking-wider mb-2" style="color: var(--text-muted);">
            Curator's Statement
            <span v-if="exhibition.curator_name" class="font-normal normal-case ml-1">— {{ exhibition.curator_name }}</span>
          </h3>
          <div 
            class="text-sm leading-relaxed prose prose-sm max-w-none" 
            style="color: var(--text-secondary);"
            v-html="exhibition.curators_statement"
          ></div>
        </div>
        
        <!-- Artist's Statement -->
        <div v-if="exhibition.artists_statement">
          <h3 class="text-xs font-semibold uppercase tracking-wider mb-2" style="color: var(--text-muted);">
            Artist's Statement
          </h3>
          <div 
            class="text-sm leading-relaxed prose prose-sm max-w-none" 
            style="color: var(--text-secondary);"
            v-html="exhibition.artists_statement"
          ></div>
        </div>
        
        <!-- Installation Photos Carousel -->
        <div v-if="exhibition.photos?.length" class="relative">
          <h3 class="text-xs font-semibold uppercase tracking-wider mb-3" style="color: var(--text-muted);">
            Installation Views
          </h3>
          
          <div class="relative">
            <!-- Scroll Left Button -->
            <button
              v-if="canScrollLeft"
              @click="scrollCarousel(-1)"
              class="absolute left-0 top-1/2 -translate-y-1/2 z-10 p-2 rounded-full shadow-lg transition-colors"
              style="background-color: var(--bg-elevated); color: var(--text-primary); border: 1px solid var(--border-color);"
            >
              <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M15 19l-7-7 7-7" />
              </svg>
            </button>
            
            <!-- Two Row Carousel -->
            <div 
              ref="carouselRef"
              class="overflow-x-auto scrollbar-hide"
              style="scroll-behavior: smooth;"
              @scroll="handleCarouselScroll"
            >
              <div class="space-y-2" style="min-width: max-content;">
                <!-- Row 1 -->
                <div class="flex gap-2">
                  <div 
                    v-for="(photo, idx) in photosRow1" 
                    :key="`row1-${idx}`"
                    class="flex-shrink-0 w-48 h-32 rounded-lg overflow-hidden"
                    style="background-color: var(--bg-tertiary);"
                  >
                    <img 
                      :src="photo.exhibition_photo"
                      :alt="photo.description || `Installation view ${idx * 2 + 1}`"
                      class="w-full h-full object-cover"
                      @contextmenu="preventContextMenu"
                      draggable="false"
                    />
                  </div>
                </div>
                <!-- Row 2 -->
                <div class="flex gap-2">
                  <div 
                    v-for="(photo, idx) in photosRow2" 
                    :key="`row2-${idx}`"
                    class="flex-shrink-0 w-48 h-32 rounded-lg overflow-hidden"
                    style="background-color: var(--bg-tertiary);"
                  >
                    <img 
                      :src="photo.exhibition_photo"
                      :alt="photo.description || `Installation view ${idx * 2 + 2}`"
                      class="w-full h-full object-cover"
                      @contextmenu="preventContextMenu"
                      draggable="false"
                    />
                  </div>
                </div>
              </div>
            </div>
            
            <!-- Scroll Right Button -->
            <button
              v-if="canScrollRight"
              @click="scrollCarousel(1)"
              class="absolute right-0 top-1/2 -translate-y-1/2 z-10 p-2 rounded-full shadow-lg transition-colors"
              style="background-color: var(--bg-elevated); color: var(--text-primary); border: 1px solid var(--border-color);"
            >
              <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 5l7 7-7 7" />
              </svg>
            </button>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<style scoped>
.scrollbar-hide {
  -ms-overflow-style: none;
  scrollbar-width: none;
}
.scrollbar-hide::-webkit-scrollbar {
  display: none;
}

/* Prevent image dragging */
img {
  -webkit-user-drag: none;
  -khtml-user-drag: none;
  -moz-user-drag: none;
  -o-user-drag: none;
  user-drag: none;
}
</style>
