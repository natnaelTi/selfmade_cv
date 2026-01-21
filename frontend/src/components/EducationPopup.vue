<script setup>
defineProps({
  education: { type: Object, required: true }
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
            v-if="education.institution_logo"
            :src="education.institution_logo"
            :alt="education.institution"
            class="w-12 h-12 rounded-lg object-cover"
          />
          <div 
            v-else 
            class="w-12 h-12 rounded-lg flex items-center justify-center text-lg font-bold"
            style="background-color: var(--bg-tertiary); color: var(--text-muted);"
          >
            {{ education.institution?.charAt(0) }}
          </div>
          <div>
            <h2 class="text-base font-semibold" style="color: var(--text-primary);">{{ education.degree }}</h2>
            <p class="text-sm" style="color: var(--text-secondary);">{{ education.institution }}</p>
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
          {{ formatDate(education.start_date) }} — {{ formatDate(education.end_date) }}
        </span>
        <span v-if="education.location" class="flex items-center gap-1">
          <svg class="w-3.5 h-3.5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M17.657 16.657L13.414 20.9a1.998 1.998 0 01-2.827 0l-4.244-4.243a8 8 0 1111.314 0z" />
            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M15 11a3 3 0 11-6 0 3 3 0 016 0z" />
          </svg>
          {{ education.location }}
        </span>
        <span v-if="education.is_current" class="px-2 py-0.5 rounded text-xs font-medium" style="background-color: var(--bg-tertiary);">
          Current
        </span>
      </div>
      
      <!-- Field of Study -->
      <div v-if="education.field_of_study" class="mb-4">
        <h3 class="text-xs font-semibold uppercase tracking-wider mb-1" style="color: var(--text-muted);">Field of Study</h3>
        <p class="text-sm" style="color: var(--text-secondary);">{{ education.field_of_study }}</p>
      </div>
      
      <!-- Grade -->
      <div v-if="education.grade" class="mb-4">
        <h3 class="text-xs font-semibold uppercase tracking-wider mb-1" style="color: var(--text-muted);">Grade / GPA</h3>
        <p class="text-sm" style="color: var(--text-secondary);">{{ education.grade }}</p>
      </div>
      
      <!-- Description -->
      <div v-if="education.description" class="mb-4">
        <h3 class="text-xs font-semibold uppercase tracking-wider mb-2" style="color: var(--text-muted);">Description</h3>
        <div class="text-xs leading-relaxed prose-content" style="color: var(--text-secondary);" v-html="education.description"></div>
      </div>
      
      <!-- Activities -->
      <div v-if="education.activities" class="mb-4">
        <h3 class="text-xs font-semibold uppercase tracking-wider mb-2" style="color: var(--text-muted);">Activities & Societies</h3>
        <p class="text-xs leading-relaxed whitespace-pre-line" style="color: var(--text-secondary);">{{ education.activities }}</p>
      </div>
      
      <!-- Links -->
      <div v-if="education.institution_url || education.certificate_url" class="flex gap-2 pt-3 border-t" style="border-color: var(--border-color);">
        <a 
          v-if="education.institution_url"
          :href="education.institution_url"
          target="_blank"
          class="btn btn-secondary text-xs"
        >
          <svg class="w-3.5 h-3.5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M21 12a9 9 0 01-9 9m9-9a9 9 0 00-9-9m9 9H3m9 9a9 9 0 01-9-9m9 9c1.657 0 3-4.03 3-9s-1.343-9-3-9m0 18c-1.657 0-3-4.03-3-9s1.343-9 3-9m-9 9a9 9 0 019-9" />
          </svg>
          Website
        </a>
        <a 
          v-if="education.certificate_url"
          :href="education.certificate_url"
          target="_blank"
          class="btn btn-secondary text-xs"
        >
          <svg class="w-3.5 h-3.5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 12h6m-6 4h6m2 5H7a2 2 0 01-2-2V5a2 2 0 012-2h5.586a1 1 0 01.707.293l5.414 5.414a1 1 0 01.293.707V19a2 2 0 01-2 2z" />
          </svg>
          Certificate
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
</style>
