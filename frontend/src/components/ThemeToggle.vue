<script setup>
import { onMounted } from 'vue'
import { theme, setTheme, initTheme } from '@/utils/theme'

const themes = [
  { value: 'light', icon: 'sun' },
  { value: 'dark', icon: 'moon' },
  { value: 'auto', icon: 'monitor' },
]

onMounted(() => {
  initTheme()
})
</script>

<template>
  <div 
    class="flex items-center gap-1 p-1 rounded-lg"
    style="background-color: var(--bg-tertiary);"
  >
    <button
      v-for="t in themes"
      :key="t.value"
      @click="setTheme(t.value)"
      class="p-2 rounded transition-colors"
      :style="{
        backgroundColor: theme === t.value ? 'var(--bg-elevated)' : 'transparent',
        color: theme === t.value ? 'var(--text-primary)' : 'var(--text-muted)',
        boxShadow: theme === t.value ? '0 1px 2px rgba(0,0,0,0.1)' : 'none'
      }"
      :title="t.value.charAt(0).toUpperCase() + t.value.slice(1)"
    >
      <!-- Sun icon -->
      <svg v-if="t.icon === 'sun'" class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
        <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 3v1m0 16v1m9-9h-1M4 12H3m15.364 6.364l-.707-.707M6.343 6.343l-.707-.707m12.728 0l-.707.707M6.343 17.657l-.707.707M16 12a4 4 0 11-8 0 4 4 0 018 0z" />
      </svg>
      <!-- Moon icon -->
      <svg v-else-if="t.icon === 'moon'" class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
        <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M20.354 15.354A9 9 0 018.646 3.646 9.003 9.003 0 0012 21a9.003 9.003 0 008.354-5.646z" />
      </svg>
      <!-- Monitor icon -->
      <svg v-else class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
        <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9.75 17L9 20l-1 1h8l-1-1-.75-3M3 13h18M5 17h14a2 2 0 002-2V5a2 2 0 00-2-2H5a2 2 0 00-2 2v10a2 2 0 002 2z" />
      </svg>
    </button>
  </div>
</template>
