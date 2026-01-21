<script setup>
import { computed } from 'vue'

const props = defineProps({
  career: { type: Object, required: true }
})

const emit = defineEmits(['close'])

function handleOverlayClick(e) {
  if (e.target === e.currentTarget) {
    emit('close')
  }
}

function formatDate(dateStr) {
  if (!dateStr) return 'Present'
  return new Date(dateStr).toLocaleDateString('en-US', {
    month: 'short',
    year: 'numeric'
  })
}

const hasReference = computed(() => {
  return props.career.reference_name || props.career.reference_email || 
         props.career.reference_phone || props.career.reference_linkedin
})
</script>

<template>
  <div 
    class="fixed inset-0 z-50 flex items-center justify-center p-4"
    style="background-color: rgba(0, 0, 0, 0.5); backdrop-filter: blur(4px);"
    @click="handleOverlayClick"
    @keydown.escape="$emit('close')"
  >
    <div 
      class="w-full max-w-lg max-h-[80vh] overflow-y-auto rounded-xl p-5"
      style="background-color: var(--bg-elevated); border: 1px solid var(--border-color);"
    >
      <!-- Header -->
      <div class="flex items-start justify-between mb-4">
        <div class="flex items-center gap-3">
          <img 
            v-if="career.company_logo"
            :src="career.company_logo"
            :alt="career.company"
            class="w-12 h-12 rounded-lg object-cover"
          />
          <div 
            v-else 
            class="w-12 h-12 rounded-lg flex items-center justify-center text-lg font-bold"
            style="background-color: var(--bg-tertiary); color: var(--text-muted);"
          >
            {{ career.company?.charAt(0) }}
          </div>
          <div>
            <h2 class="text-base font-semibold" style="color: var(--text-primary);">{{ career.role }}</h2>
            <p class="text-sm" style="color: var(--text-secondary);">{{ career.company }}</p>
          </div>
        </div>
        <button 
          @click="$emit('close')"
          class="p-1.5 rounded-lg hover:bg-[var(--bg-tertiary)] transition-colors"
          style="color: var(--text-muted);"
        >
          <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M6 18L18 6M6 6l12 12" />
          </svg>
        </button>
      </div>
      
      <!-- Meta -->
      <div class="flex flex-wrap items-center gap-4 mb-4 text-xs" style="color: var(--text-muted);">
        <span class="flex items-center gap-1">
          <svg class="w-3.5 h-3.5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M8 7V3m8 4V3m-9 8h10M5 21h14a2 2 0 002-2V7a2 2 0 00-2-2H5a2 2 0 00-2 2v12a2 2 0 002 2z" />
          </svg>
          {{ formatDate(career.start_date) }} — {{ formatDate(career.end_date) }}
        </span>
        <span v-if="career.location" class="flex items-center gap-1">
          <svg class="w-3.5 h-3.5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M17.657 16.657L13.414 20.9a1.998 1.998 0 01-2.827 0l-4.244-4.243a8 8 0 1111.314 0z" />
            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M15 11a3 3 0 11-6 0 3 3 0 016 0z" />
          </svg>
          {{ career.location }}
        </span>
        <span v-if="career.is_current" class="px-2 py-0.5 rounded text-xs font-medium" style="background-color: var(--bg-tertiary);">
          Current
        </span>
      </div>
      
      <!-- Summary -->
      <div v-if="career.summary" class="mb-4">
        <div class="text-sm leading-relaxed prose-content" style="color: var(--text-secondary);" v-html="career.summary"></div>
      </div>
      
      <!-- Responsibilities -->
      <div v-if="career.responsibilities" class="mb-4">
        <h3 class="text-xs font-semibold uppercase tracking-wider mb-2" style="color: var(--text-muted);">Responsibilities</h3>
        <div class="text-xs leading-relaxed prose-content" style="color: var(--text-secondary);" v-html="career.responsibilities"></div>
      </div>
      
      <!-- Achievements -->
      <div v-if="career.achievements" class="mb-4">
        <h3 class="text-xs font-semibold uppercase tracking-wider mb-2" style="color: var(--text-muted);">Achievements</h3>
        <div class="text-xs leading-relaxed prose-content" style="color: var(--text-secondary);" v-html="career.achievements"></div>
      </div>
      
      <!-- Contributions -->
      <div v-if="career.contributions" class="mb-4">
        <h3 class="text-xs font-semibold uppercase tracking-wider mb-2" style="color: var(--text-muted);">Contributions</h3>
        <div class="text-xs leading-relaxed prose-content" style="color: var(--text-secondary);" v-html="career.contributions"></div>
      </div>
      
      <!-- Reference Contact -->
      <div v-if="hasReference" class="mb-4 p-3 rounded-lg" style="background-color: var(--bg-tertiary);">
        <h3 class="text-xs font-semibold uppercase tracking-wider mb-2" style="color: var(--text-muted);">Reference</h3>
        <div class="space-y-1">
          <p v-if="career.reference_name" class="text-sm font-medium" style="color: var(--text-primary);">
            {{ career.reference_name }}
            <span v-if="career.reference_title" class="font-normal text-xs" style="color: var(--text-muted);"> — {{ career.reference_title }}</span>
          </p>
          <div class="flex flex-wrap gap-2 mt-2">
            <a 
              v-if="career.reference_email"
              :href="`mailto:${career.reference_email}`"
              class="inline-flex items-center gap-1 text-xs px-2 py-1 rounded"
              style="background-color: var(--bg-secondary); color: var(--text-secondary);"
            >
              <svg class="w-3 h-3" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M3 8l7.89 5.26a2 2 0 002.22 0L21 8M5 19h14a2 2 0 002-2V7a2 2 0 00-2-2H5a2 2 0 00-2 2v10a2 2 0 002 2z" />
              </svg>
              Email
            </a>
            <a 
              v-if="career.reference_phone"
              :href="`tel:${career.reference_phone}`"
              class="inline-flex items-center gap-1 text-xs px-2 py-1 rounded"
              style="background-color: var(--bg-secondary); color: var(--text-secondary);"
            >
              <svg class="w-3 h-3" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M3 5a2 2 0 012-2h3.28a1 1 0 01.948.684l1.498 4.493a1 1 0 01-.502 1.21l-2.257 1.13a11.042 11.042 0 005.516 5.516l1.13-2.257a1 1 0 011.21-.502l4.493 1.498a1 1 0 01.684.949V19a2 2 0 01-2 2h-1C9.716 21 3 14.284 3 6V5z" />
              </svg>
              Phone
            </a>
            <a 
              v-if="career.reference_linkedin"
              :href="career.reference_linkedin"
              target="_blank"
              class="inline-flex items-center gap-1 text-xs px-2 py-1 rounded"
              style="background-color: var(--bg-secondary); color: var(--text-secondary);"
            >
              <svg class="w-3 h-3" fill="currentColor" viewBox="0 0 24 24">
                <path d="M19 0h-14c-2.761 0-5 2.239-5 5v14c0 2.761 2.239 5 5 5h14c2.762 0 5-2.239 5-5v-14c0-2.761-2.238-5-5-5zm-11 19h-3v-11h3v11zm-1.5-12.268c-.966 0-1.75-.79-1.75-1.764s.784-1.764 1.75-1.764 1.75.79 1.75 1.764-.783 1.764-1.75 1.764zm13.5 12.268h-3v-5.604c0-3.368-4-3.113-4 0v5.604h-3v-11h3v1.765c1.396-2.586 7-2.777 7 2.476v6.759z"/>
              </svg>
              LinkedIn
            </a>
          </div>
        </div>
      </div>
      
      <!-- Links -->
      <div v-if="career.company_url || career.linkedin_url" class="flex gap-2 pt-3 border-t" style="border-color: var(--border-color);">
        <a 
          v-if="career.company_url"
          :href="career.company_url"
          target="_blank"
          class="btn btn-secondary text-xs"
        >
          <svg class="w-3.5 h-3.5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M21 12a9 9 0 01-9 9m9-9a9 9 0 00-9-9m9 9H3m9 9a9 9 0 01-9-9m9 9c1.657 0 3-4.03 3-9s-1.343-9-3-9m0 18c-1.657 0-3-4.03-3-9s1.343-9 3-9m-9 9a9 9 0 019-9" />
          </svg>
          Website
        </a>
        <a 
          v-if="career.linkedin_url"
          :href="career.linkedin_url"
          target="_blank"
          class="btn btn-secondary text-xs"
        >
          <svg class="w-3.5 h-3.5" fill="currentColor" viewBox="0 0 24 24">
            <path d="M19 0h-14c-2.761 0-5 2.239-5 5v14c0 2.761 2.239 5 5 5h14c2.762 0 5-2.239 5-5v-14c0-2.761-2.238-5-5-5zm-11 19h-3v-11h3v11zm-1.5-12.268c-.966 0-1.75-.79-1.75-1.764s.784-1.764 1.75-1.764 1.75.79 1.75 1.764-.783 1.764-1.75 1.764zm13.5 12.268h-3v-5.604c0-3.368-4-3.113-4 0v5.604h-3v-11h3v1.765c1.396-2.586 7-2.777 7 2.476v6.759z"/>
          </svg>
          LinkedIn
        </a>
      </div>
    </div>
  </div>
</template>

<style scoped>
.prose-content :deep(p) {
  margin-bottom: 0.5rem;
}
.prose-content :deep(p:last-child) {
  margin-bottom: 0;
}
.prose-content :deep(ul), .prose-content :deep(ol) {
  margin-left: 1.25rem;
  margin-bottom: 0.5rem;
}
.prose-content :deep(li) {
  margin-bottom: 0.25rem;
}
.prose-content :deep(a) {
  color: var(--text-primary);
  text-decoration: underline;
}
</style>
