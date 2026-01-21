<script setup>
import { computed } from 'vue'

const props = defineProps({
  title: { type: String, required: true },
  content: { type: String, default: '' },
  date: { type: String, default: '' },
  icon: { type: String, default: '' },
  url: { type: String, default: '' },
  isExternal: { type: Boolean, default: false },
  compact: { type: Boolean, default: false }
})

function formatDate(dateStr) {
  if (!dateStr) return ''
  return new Date(dateStr).toLocaleDateString('en-US', {
    month: 'short',
    day: 'numeric',
    year: 'numeric'
  })
}

const isClickable = computed(() => !!props.url)
</script>

<template>
  <component
    :is="url ? (isExternal ? 'a' : 'router-link') : 'div'"
    :to="!isExternal && url ? url : undefined"
    :href="isExternal && url ? url : undefined"
    :target="isExternal ? '_blank' : undefined"
    class="card block w-full"
    :class="[
      compact ? 'p-3' : 'p-4',
      isClickable ? 'cursor-pointer hover:border-[var(--text-muted)]' : ''
    ]"
  >
    <div class="flex gap-3">
      <div v-if="icon" class="flex-shrink-0">
        <img :src="icon" alt="" class="w-10 h-10 rounded-lg object-cover" />
      </div>
      <div class="flex-1 min-w-0">
        <div class="flex items-start justify-between gap-2">
          <h3 
            class="font-medium leading-tight"
            :class="compact ? 'text-xs' : 'text-sm'"
            style="color: var(--text-primary);"
          >
            {{ title }}
          </h3>
          <span v-if="isClickable && !compact" class="flex-shrink-0" style="color: var(--text-muted);">
            <svg v-if="isExternal" class="w-3.5 h-3.5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M10 6H6a2 2 0 00-2 2v10a2 2 0 002 2h10a2 2 0 002-2v-4M14 4h6m0 0v6m0-6L10 14" />
            </svg>
            <svg v-else class="w-3.5 h-3.5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 5l7 7-7 7" />
            </svg>
          </span>
        </div>
        <div 
          v-if="content && !compact" 
          class="text-xs mt-1 prose-content line-clamp-3"
          style="color: var(--text-secondary);"
          v-html="content"
        ></div>
        <p 
          class="text-xs mt-2"
          style="color: var(--text-muted);"
        >
          {{ formatDate(date) }}
        </p>
      </div>
    </div>
  </component>
</template>

<style scoped>
.prose-content :deep(p) {
  margin: 0;
}
.prose-content :deep(a) {
  color: var(--text-primary);
  text-decoration: underline;
}
.line-clamp-3 {
  display: -webkit-box;
  -webkit-line-clamp: 3;
  -webkit-box-orient: vertical;
  overflow: hidden;
}
</style>
