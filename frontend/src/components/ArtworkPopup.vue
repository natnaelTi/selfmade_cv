<script setup>
import { ref, onMounted, onUnmounted } from 'vue'

const props = defineProps({
  artwork: { type: Object, required: true }
})

const emit = defineEmits(['close'])

const imageContainer = ref(null)
const isFullscreen = ref(false)
const zoomLevel = ref(1)
const zoomPosition = ref({ x: 50, y: 50 })

function handleOverlayClick(e) {
  if (e.target === e.currentTarget) {
    emit('close')
  }
}

function handleImageMouseMove(e) {
  if (!imageContainer.value) return
  
  const rect = imageContainer.value.getBoundingClientRect()
  const x = ((e.clientX - rect.left) / rect.width) * 100
  const y = ((e.clientY - rect.top) / rect.height) * 100
  
  zoomPosition.value = { x, y }
  zoomLevel.value = 2.5
}

function handleImageMouseLeave() {
  zoomLevel.value = 1
  zoomPosition.value = { x: 50, y: 50 }
}

function toggleFullscreen() {
  if (!document.fullscreenElement) {
    imageContainer.value?.requestFullscreen()
    isFullscreen.value = true
  } else {
    document.exitFullscreen()
    isFullscreen.value = false
  }
}

function handleFullscreenChange() {
  isFullscreen.value = !!document.fullscreenElement
}

function preventContextMenu(e) {
  e.preventDefault()
  return false
}

function formatSize() {
  const { length, width, height, uom, uom_name } = props.artwork
  const unit = uom_name || uom || ''
  if (height) {
    return `${length} × ${width} × ${height} ${unit}`
  }
  return `${length} × ${width} ${unit}`
}

function formatPrice(price) {
  if (!price) return ''
  return new Intl.NumberFormat('en-US', {
    style: 'currency',
    currency: 'USD',
    minimumFractionDigits: 0
  }).format(price)
}

onMounted(() => {
  document.addEventListener('fullscreenchange', handleFullscreenChange)
  document.addEventListener('keydown', handleKeydown)
})

onUnmounted(() => {
  document.removeEventListener('fullscreenchange', handleFullscreenChange)
  document.removeEventListener('keydown', handleKeydown)
})

function handleKeydown(e) {
  if (e.key === 'Escape') {
    if (isFullscreen.value) {
      document.exitFullscreen()
    } else {
      emit('close')
    }
  }
}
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
      <!-- Image Container with Zoom -->
      <div 
        ref="imageContainer"
        class="relative overflow-hidden cursor-crosshair"
        style="background-color: #000;"
        @mousemove="handleImageMouseMove"
        @mouseleave="handleImageMouseLeave"
        @contextmenu="preventContextMenu"
      >
        <img 
          :src="artwork.picture"
          :alt="artwork.title"
          class="w-full object-contain transition-transform duration-150"
          :style="{
            transform: `scale(${zoomLevel})`,
            transformOrigin: `${zoomPosition.x}% ${zoomPosition.y}%`,
            maxHeight: '60vh',
            userSelect: 'none',
            pointerEvents: 'none'
          }"
          draggable="false"
        />
        
        <!-- Fullscreen Button -->
        <button
          @click.stop="toggleFullscreen"
          class="absolute bottom-4 right-4 p-2 rounded-lg transition-colors"
          style="background-color: rgba(0, 0, 0, 0.6); color: white;"
          title="View Fullscreen"
        >
          <svg v-if="!isFullscreen" class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M4 8V4m0 0h4M4 4l5 5m11-1V4m0 0h-4m4 0l-5 5M4 16v4m0 0h4m-4 0l5-5m11 5l-5-5m5 5v-4m0 4h-4" />
          </svg>
          <svg v-else class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M6 18L18 6M6 6l12 12" />
          </svg>
        </button>
        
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
      
      <!-- Artwork Details -->
      <div class="p-5">
        <h2 class="text-xl font-semibold mb-2" style="font-family: var(--font-heading); color: var(--text-primary);">
          {{ artwork.title }}
        </h2>
        
        <div class="flex flex-wrap items-center gap-4 mb-4 text-sm" style="color: var(--text-secondary);">
          <span v-if="artwork.medium_name || artwork.medium" class="flex items-center gap-1">
            <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M7 21a4 4 0 01-4-4V5a2 2 0 012-2h4a2 2 0 012 2v12a4 4 0 01-4 4zm0 0h12a2 2 0 002-2v-4a2 2 0 00-2-2h-2.343M11 7.343l1.657-1.657a2 2 0 012.828 0l2.829 2.829a2 2 0 010 2.828l-8.486 8.485M7 17h.01" />
            </svg>
            {{ artwork.medium_name || artwork.medium }}
          </span>
          
          <span v-if="artwork.length && artwork.width" class="flex items-center gap-1">
            <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M4 8V4m0 0h4M4 4l5 5m11-1V4m0 0h-4m4 0l-5 5M4 16v4m0 0h4m-4 0l5-5m11 5l-5-5m5 5v-4m0 4h-4" />
            </svg>
            {{ formatSize() }}
          </span>
          
          <span v-if="artwork.completion_year" class="flex items-center gap-1">
            <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M8 7V3m8 4V3m-9 8h10M5 21h14a2 2 0 002-2V7a2 2 0 00-2-2H5a2 2 0 00-2 2v12a2 2 0 002 2z" />
            </svg>
            {{ artwork.completion_year }}
          </span>
        </div>
        
        <!-- Description / Artist Statement -->
        <div v-if="artwork.description" class="mb-4">
          <p class="text-sm leading-relaxed whitespace-pre-line" style="color: var(--text-secondary);">
            {{ artwork.description }}
          </p>
        </div>
        
        <!-- Price -->
        <div v-if="artwork.for_sale && artwork.price" class="pt-4 border-t" style="border-color: var(--border-color);">
          <div class="flex items-center justify-between">
            <span class="text-xs font-medium uppercase tracking-wider" style="color: var(--text-muted);">Price</span>
            <span class="text-lg font-semibold" style="color: var(--text-primary);">
              {{ formatPrice(artwork.price) }}
            </span>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<style scoped>
/* Prevent image dragging and selection */
img {
  -webkit-user-drag: none;
  -khtml-user-drag: none;
  -moz-user-drag: none;
  -o-user-drag: none;
  user-drag: none;
}
</style>
