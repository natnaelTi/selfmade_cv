<script setup>
import { ref, onMounted, computed } from 'vue'
import { getStudio } from '@/data/api'
import ArtworkPopup from '@/components/ArtworkPopup.vue'
import ExhibitionPopup from '@/components/ExhibitionPopup.vue'
import ArtistPopup from '@/components/ArtistPopup.vue'

const data = ref(null)
const loading = ref(true)
const error = ref(null)
const selectedArtwork = ref(null)
const selectedExhibition = ref(null)
const showArtistPopup = ref(false)

const artist = computed(() => data.value?.artist || null)
const studioIntro = computed(() => data.value?.studio_intro || '')
const studioUrl = computed(() => data.value?.studio_url || '')

onMounted(async () => {
  try {
    const response = await getStudio()
    if (response.status === 'success') {
      data.value = response.data
    } else {
      error.value = response.message || 'Failed to load studio'
    }
  } catch (e) {
    error.value = e.message
  } finally {
    loading.value = false
  }
})

function formatDate(dateStr) {
  if (!dateStr) return ''
  return new Date(dateStr).toLocaleDateString('en-US', {
    month: 'short',
    year: 'numeric'
  })
}
</script>

<template>
  <div class="pt-12">
    <div v-if="loading" class="text-center py-20" style="color: var(--text-muted);">Loading...</div>
    <div v-else-if="error" class="text-center py-20" style="color: var(--text-muted);">{{ error }}</div>
    
    <template v-else-if="data">
      <!-- Header -->
      <div class="flex items-center justify-between mb-4">
        <h1 class="text-2xl font-bold" style="font-family: var(--font-heading); color: var(--text-primary);">
          Studio
        </h1>
        <a 
          v-if="studioUrl"
          :href="studioUrl"
          target="_blank"
          class="btn btn-secondary text-xs"
        >
          <svg class="w-3.5 h-3.5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M10 6H6a2 2 0 00-2 2v10a2 2 0 002 2h10a2 2 0 002-2v-4M14 4h6m0 0v6m0-6L10 14" />
          </svg>
          Visit Full Studio
        </a>
      </div>
      
      <!-- Intro Text -->
      <div 
        v-if="studioIntro" 
        class="text-sm mb-10 leading-relaxed prose-content"
        style="color: var(--text-secondary);"
        v-html="studioIntro"
      ></div>
      
      <!-- 1. Featured Artworks Section -->
      <section class="mb-8">
        <h2 class="text-sm font-semibold mb-3 uppercase tracking-wider" style="color: var(--text-muted);">
          Featured Artworks
        </h2>
        
        <div v-if="data.artworks?.length" class="grid grid-cols-2 sm:grid-cols-3 md:grid-cols-4 gap-3">
          <button
            v-for="artwork in data.artworks"
            :key="artwork.name"
            @click="selectedArtwork = artwork"
            class="group relative aspect-square overflow-hidden rounded-lg cursor-pointer"
            style="background-color: var(--bg-tertiary);"
          >
            <img 
              :src="artwork.picture"
              :alt="artwork.title"
              class="w-full h-full object-cover transition-transform duration-300 group-hover:scale-105"
              @contextmenu.prevent
              draggable="false"
            />
            <div class="absolute inset-0 bg-gradient-to-t from-black/70 via-transparent to-transparent opacity-0 group-hover:opacity-100 transition-opacity duration-300">
              <div class="absolute bottom-0 left-0 right-0 p-2">
                <h3 class="text-xs font-medium text-white truncate">{{ artwork.title }}</h3>
              </div>
            </div>
          </button>
        </div>
        
        <p v-else class="text-sm" style="color: var(--text-muted);">No featured artworks yet.</p>
      </section>
      
      <!-- 2. Artist Bio Section -->
      <section v-if="artist" class="mb-8">
        <h2 class="text-sm font-semibold mb-3 uppercase tracking-wider" style="color: var(--text-muted);">
          About the Artist
        </h2>
        <div class="card p-4 relative" style="max-height: 180px;">
          <div class="flex items-start gap-3 h-full">
            <!-- Artist Photo -->
            <div class="flex-shrink-0">
              <img 
                v-if="artist.profile_picture"
                :src="artist.profile_picture"
                :alt="artist.name"
                class="w-12 h-12 rounded-full object-cover"
                style="border: 2px solid var(--border-color);"
              />
              <div 
                v-else
                class="w-12 h-12 rounded-full flex items-center justify-center text-lg font-bold"
                style="background-color: var(--bg-tertiary); color: var(--text-muted);"
              >
                {{ artist.first_name?.charAt(0) || '?' }}
              </div>
            </div>
            
            <!-- Artist Info -->
            <div class="flex-1 min-w-0 pr-8 overflow-hidden">
              <div class="flex items-center justify-between mb-1">
                <h3 class="text-sm font-semibold" style="color: var(--text-primary);">
                  {{ artist.name }}
                </h3>
                <span v-if="artist.country" class="text-[10px]" style="color: var(--text-muted);">
                  {{ artist.country }}
                </span>
              </div>
              
              <!-- Bio - scrollable -->
              <div 
                v-if="artist.bio" 
                class="text-xs leading-relaxed overflow-y-auto prose prose-sm max-w-none bio-scroll"
                style="color: var(--text-secondary); max-height: 100px;"
                v-html="artist.bio"
              ></div>
              
              <!-- Contact for Studio Visits -->
              <div v-if="artist.email || artist.phone" class="flex flex-wrap items-center gap-2 mt-2 pt-2 border-t" style="border-color: var(--border-color);">
                <span class="text-[10px] font-medium" style="color: var(--text-muted);">Studio Visits:</span>
                <a 
                  v-if="artist.email"
                  :href="`mailto:${artist.email}?subject=Studio Visit Inquiry`"
                  class="inline-flex items-center gap-1 text-[10px] px-2 py-0.5 rounded"
                  style="background-color: var(--bg-tertiary); color: var(--text-secondary);"
                >
                  <svg class="w-2.5 h-2.5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                    <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M3 8l7.89 5.26a2 2 0 002.22 0L21 8M5 19h14a2 2 0 002-2V7a2 2 0 00-2-2H5a2 2 0 00-2 2v10a2 2 0 002 2z" />
                  </svg>
                  Email
                </a>
                <a 
                  v-if="artist.phone"
                  :href="`tel:${artist.phone}`"
                  class="inline-flex items-center gap-1 text-[10px] px-2 py-0.5 rounded"
                  style="background-color: var(--bg-tertiary); color: var(--text-secondary);"
                >
                  <svg class="w-2.5 h-2.5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                    <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M3 5a2 2 0 012-2h3.28a1 1 0 01.948.684l1.498 4.493a1 1 0 01-.502 1.21l-2.257 1.13a11.042 11.042 0 005.516 5.516l1.13-2.257a1 1 0 011.21-.502l4.493 1.498a1 1 0 01.684.949V19a2 2 0 01-2 2h-1C9.716 21 3 14.284 3 6V5z" />
                  </svg>
                  Call
                </a>
              </div>
            </div>
          </div>
          
          <!-- Expand Button (bottom right corner) -->
          <button
            @click="showArtistPopup = true"
            class="absolute bottom-3 right-3 p-1.5 rounded-lg transition-colors hover:bg-[var(--bg-tertiary)]"
            style="color: var(--text-muted);"
            title="View full artist details"
          >
            <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M4 8V4m0 0h4M4 4l5 5m11-1V4m0 0h-4m4 0l-5 5M4 16v4m0 0h4m-4 0l5-5m11 5l-5-5m5 5v-4m0 4h-4" />
            </svg>
          </button>
        </div>
      </section>
      
      <!-- 3. Featured Exhibitions Section -->
      <section>
        <h2 class="text-sm font-semibold mb-3 uppercase tracking-wider" style="color: var(--text-muted);">
          Featured Exhibitions
        </h2>
        
        <div v-if="data.exhibitions?.length" class="space-y-3">
          <button
            v-for="exhibition in data.exhibitions"
            :key="exhibition.name"
            @click="selectedExhibition = exhibition"
            class="w-full text-left card overflow-hidden hover:border-[var(--text-muted)] transition-colors"
          >
            <div class="relative h-28 overflow-hidden">
              <img 
                :src="exhibition.banner"
                :alt="exhibition.title"
                class="w-full h-full object-cover"
                @contextmenu.prevent
                draggable="false"
              />
              <div class="absolute inset-0 bg-gradient-to-t from-black/80 via-black/20 to-transparent">
                <div class="absolute bottom-0 left-0 right-0 p-3">
                  <h3 class="text-sm font-semibold text-white mb-0.5">{{ exhibition.title }}</h3>
                  <div class="flex items-center gap-3 text-[10px] text-white/80">
                    <span class="flex items-center gap-1">
                      <svg class="w-3 h-3" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                        <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M8 7V3m8 4V3m-9 8h10M5 21h14a2 2 0 002-2V7a2 2 0 00-2-2H5a2 2 0 00-2 2v12a2 2 0 002 2z" />
                      </svg>
                      {{ formatDate(exhibition.opening_date) }} - {{ formatDate(exhibition.closing_date) }}
                    </span>
                    <span v-if="exhibition.location || exhibition.gallery_name" class="flex items-center gap-1">
                      <svg class="w-3 h-3" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                        <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M17.657 16.657L13.414 20.9a1.998 1.998 0 01-2.827 0l-4.244-4.243a8 8 0 1111.314 0z" />
                        <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M15 11a3 3 0 11-6 0 3 3 0 016 0z" />
                      </svg>
                      {{ exhibition.location || exhibition.gallery_name }}
                    </span>
                  </div>
                </div>
              </div>
            </div>
          </button>
        </div>
        
        <p v-else class="text-sm" style="color: var(--text-muted);">No featured exhibitions yet.</p>
      </section>
    </template>
    
    <!-- Artwork Popup -->
    <ArtworkPopup 
      v-if="selectedArtwork" 
      :artwork="selectedArtwork" 
      @close="selectedArtwork = null" 
    />
    
    <!-- Exhibition Popup -->
    <ExhibitionPopup 
      v-if="selectedExhibition" 
      :exhibition="selectedExhibition" 
      @close="selectedExhibition = null" 
    />
    
    <!-- Artist Popup -->
    <ArtistPopup 
      v-if="showArtistPopup && artist" 
      :artist="artist" 
      @close="showArtistPopup = false" 
    />
  </div>
</template>

<style scoped>
/* Custom scrollbar for bio section */
.bio-scroll::-webkit-scrollbar {
  width: 4px;
}
.bio-scroll::-webkit-scrollbar-track {
  background: var(--bg-tertiary);
  border-radius: 2px;
}
.bio-scroll::-webkit-scrollbar-thumb {
  background: var(--border-color);
  border-radius: 2px;
}

/* Prose content styles */
.prose-content :deep(p) {
  margin-bottom: 0.5rem;
}
.prose-content :deep(p:last-child) {
  margin-bottom: 0;
}
.prose-content :deep(a) {
  color: var(--text-primary);
  text-decoration: underline;
}
</style>
