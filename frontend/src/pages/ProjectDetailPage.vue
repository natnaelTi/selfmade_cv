<script setup>
import { ref, onMounted, onUnmounted, watch, nextTick } from 'vue'
import { useRoute } from 'vue-router'
import { getProject } from '@/data/api'

const route = useRoute()
const project = ref(null)
const loading = ref(true)
const error = ref(null)
const contentRef = ref(null)
const headers = ref([])
const activeHeaderId = ref(null)
const showFloatingNav = ref(false)

async function loadProject() {
  loading.value = true
  error.value = null
  headers.value = []
  activeHeaderId.value = null
  showFloatingNav.value = false
  
  try {
    const response = await getProject(route.params.slug)
    if (response.status === 'success') {
      project.value = response.data
      await nextTick()
      extractHeaders()
    } else {
      error.value = response.message
    }
  } catch (e) {
    error.value = e.message
  } finally {
    loading.value = false
  }
}

function extractHeaders() {
  if (!contentRef.value) return
  
  const headerElements = contentRef.value.querySelectorAll('h1, h2, h3, h4, h5, h6')
  headers.value = Array.from(headerElements).map((el, index) => {
    const id = `header-${index}`
    el.id = id
    return {
      id,
      text: el.textContent,
      tag: el.tagName.toLowerCase(),
      element: el
    }
  })
  
  if (headers.value.length > 0) {
    handleScroll()
  }
}

function handleScroll() {
  if (!headers.value.length) return
  
  const scrollTop = window.scrollY
  const viewportHeight = window.innerHeight
  const offset = 120
  
  let firstHeaderPassed = false
  let lastPassedHeader = null
  
  for (const header of headers.value) {
    if (header.element) {
      const rect = header.element.getBoundingClientRect()
      if (rect.top < offset) {
        firstHeaderPassed = true
        lastPassedHeader = header
      }
    }
  }
  
  showFloatingNav.value = firstHeaderPassed
  activeHeaderId.value = lastPassedHeader?.id || null
}

function scrollToHeader(header) {
  if (header.element) {
    const elementPosition = header.element.getBoundingClientRect().top + window.scrollY
    window.scrollTo({
      top: elementPosition - 100,
      behavior: 'smooth'
    })
  }
}

function getHeaderLevel(tag) {
  const level = parseInt(tag.replace('h', ''))
  return level
}

function formatDate(dateStr) {
  if (!dateStr) return ''
  return new Date(dateStr).toLocaleDateString('en-US', {
    month: 'long',
    year: 'numeric'
  })
}

onMounted(() => {
  loadProject()
  window.addEventListener('scroll', handleScroll)
})

onUnmounted(() => {
  window.removeEventListener('scroll', handleScroll)
})

watch(() => route.params.slug, loadProject)
</script>

<template>
  <div class="relative">
    <!-- Back link -->
    <router-link 
      to="/projects" 
      class="inline-flex items-center gap-1 text-xs mb-4 transition-colors"
      style="color: var(--text-muted);"
    >
      <svg class="w-3.5 h-3.5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
        <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M15 19l-7-7 7-7" />
      </svg>
      Back to Projects
    </router-link>
    
    <div v-if="loading" class="text-center py-10" style="color: var(--text-muted);">Loading...</div>
    <div v-else-if="error" class="text-center py-10 text-red-500">{{ error }}</div>
    
    <div v-else-if="project">
      <!-- Cover Image -->
      <div v-if="project.cover_image" class="relative h-56 rounded-lg overflow-hidden mb-6">
        <img
          :src="project.cover_image"
          :alt="project.title"
          class="w-full h-full object-cover"
        />
        <div class="absolute inset-0 bg-gradient-to-t from-black/40 to-transparent"></div>
      </div>
      
      <!-- Header -->
      <div class="mb-6">
        <div class="flex items-start justify-between gap-3 mb-2">
          <h1 class="text-2xl font-bold" style="font-family: var(--font-heading); color: var(--text-primary);">
            {{ project.title }}
          </h1>
          <span 
            v-if="project.category"
            class="text-[10px] px-2 py-0.5 rounded flex-shrink-0"
            style="background-color: var(--bg-tertiary); color: var(--text-muted);"
          >
            {{ project.category }}
          </span>
        </div>
        
        <p v-if="project.date" class="text-xs mb-3" style="color: var(--text-muted);">
          {{ formatDate(project.date) }}
        </p>
        
        <!-- Tags -->
        <div v-if="project.tags?.length" class="flex flex-wrap gap-1.5">
          <span
            v-for="tag in project.tags"
            :key="tag"
            class="text-[10px] px-2 py-0.5 rounded-full"
            style="background-color: var(--bg-secondary); color: var(--text-secondary);"
          >
            {{ tag }}
          </span>
        </div>
      </div>
      
      <!-- Description Content -->
      <div 
        ref="contentRef"
        class="prose prose-sm max-w-none mb-6"
        style="color: var(--text-secondary);"
        v-html="project.description"
      ></div>
      
      <!-- Visit Project Link -->
      <a
        v-if="project.link"
        :href="project.link"
        target="_blank"
        class="inline-flex items-center gap-2 px-4 py-2 rounded-lg text-sm font-medium transition-opacity hover:opacity-90"
        style="background-color: var(--text-primary); color: var(--bg-primary);"
      >
        Visit Project
        <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
          <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M10 6H6a2 2 0 00-2 2v10a2 2 0 002 2h10a2 2 0 002-2v-4M14 4h6m0 0v6m0-6L10 14" />
        </svg>
      </a>
    </div>
    
    <!-- Floating Header Navigation - hidden on mobile -->
    <Transition name="slide-fade">
      <div 
        v-if="showFloatingNav && headers.length > 0"
        class="fixed z-40 hidden lg:block"
        style="left: calc(14rem + 1rem); top: 50%; transform: translateY(-50%);"
      >
        <div class="flex flex-col gap-2">
          <button
            v-for="header in headers"
            :key="header.id"
            @click="scrollToHeader(header)"
            class="group relative flex items-center"
          >
            <!-- Indicator dot -->
            <div 
              class="rounded-full transition-all group-hover:scale-125"
              :class="{
                'w-3 h-3': getHeaderLevel(header.tag) === 1,
                'w-2.5 h-2.5': getHeaderLevel(header.tag) === 2,
                'w-2 h-2': getHeaderLevel(header.tag) >= 3
              }"
              :style="{
                backgroundColor: activeHeaderId === header.id ? 'var(--text-primary)' : 'var(--text-muted)',
                opacity: activeHeaderId === header.id ? 1 : 0.5
              }"
            ></div>
            
            <!-- Label (shows on hover) -->
            <span 
              class="absolute left-6 whitespace-nowrap px-2 py-1 rounded text-[10px] font-medium opacity-0 group-hover:opacity-100 transition-opacity pointer-events-none"
              style="background-color: var(--bg-elevated); color: var(--text-primary); border: 1px solid var(--border-color); box-shadow: 0 2px 8px rgba(0,0,0,0.1);"
            >
              {{ header.text }}
            </span>
          </button>
        </div>
      </div>
    </Transition>
  </div>
</template>

<style scoped>
.prose :deep(h1),
.prose :deep(h2),
.prose :deep(h3),
.prose :deep(h4),
.prose :deep(h5),
.prose :deep(h6) {
  color: var(--text-primary);
  font-family: var(--font-heading);
  margin-top: 1.5em;
  margin-bottom: 0.5em;
  scroll-margin-top: 100px;
}

.prose :deep(h1) {
  font-size: 1.5rem;
  font-weight: 700;
}

.prose :deep(h2) {
  font-size: 1.25rem;
  font-weight: 600;
}

.prose :deep(h3) {
  font-size: 1.1rem;
  font-weight: 600;
}

.prose :deep(h4),
.prose :deep(h5),
.prose :deep(h6) {
  font-size: 1rem;
  font-weight: 600;
}

.prose :deep(p) {
  margin-bottom: 1em;
  line-height: 1.7;
}

.prose :deep(ul),
.prose :deep(ol) {
  margin-bottom: 1em;
  padding-left: 1.5em;
}

.prose :deep(li) {
  margin-bottom: 0.25em;
}

.prose :deep(a) {
  color: var(--text-primary);
  text-decoration: underline;
}

.prose :deep(blockquote) {
  border-left: 3px solid var(--border-color);
  padding-left: 1em;
  margin: 1em 0;
  font-style: italic;
  color: var(--text-muted);
}

.prose :deep(code) {
  background-color: var(--bg-tertiary);
  padding: 0.125em 0.25em;
  border-radius: 0.25em;
  font-size: 0.9em;
}

.prose :deep(pre) {
  background-color: var(--bg-tertiary);
  padding: 1em;
  border-radius: 0.5em;
  overflow-x: auto;
  margin: 1em 0;
}

.prose :deep(img) {
  max-width: 100%;
  border-radius: 0.5em;
  margin: 1em 0;
}

/* Transition for floating nav */
.slide-fade-enter-active,
.slide-fade-leave-active {
  transition: all 0.3s ease;
}

.slide-fade-enter-from,
.slide-fade-leave-to {
  opacity: 0;
  transform: translate(-10px, -50%);
}
</style>
