<script setup>
import { ref } from 'vue'
import { login } from '@/data/api'

const emit = defineEmits(['close', 'loggedIn'])

const email = ref('')
const password = ref('')
const loading = ref(false)
const error = ref('')

async function handleSubmit() {
  if (!email.value || !password.value) {
    error.value = 'Please enter email and password'
    return
  }
  
  loading.value = true
  error.value = ''
  
  try {
    const response = await login(email.value, password.value)
    if (response.status === 'success') {
      emit('loggedIn', response.data)
      emit('close')
    } else {
      error.value = response.message || 'Login failed'
    }
  } catch (e) {
    error.value = 'An error occurred. Please try again.'
  } finally {
    loading.value = false
  }
}

function handleOverlayClick(e) {
  if (e.target === e.currentTarget) {
    emit('close')
  }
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
      class="w-full max-w-sm rounded-xl p-6"
      style="background-color: var(--bg-elevated); border: 1px solid var(--border-color);"
    >
      <!-- Header -->
      <div class="flex items-center justify-between mb-6">
        <h2 class="text-lg font-semibold" style="color: var(--text-primary);">Login</h2>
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
      
      <!-- Error Message -->
      <div 
        v-if="error" 
        class="mb-4 p-3 rounded-lg text-xs"
        style="background-color: rgba(239, 68, 68, 0.1); color: #ef4444;"
      >
        {{ error }}
      </div>
      
      <!-- Form -->
      <form @submit.prevent="handleSubmit" class="space-y-4">
        <div>
          <label class="block text-xs font-medium mb-1.5" style="color: var(--text-muted);">Email</label>
          <input
            v-model="email"
            type="email"
            placeholder="your@email.com"
            class="w-full px-3 py-2 rounded-lg text-sm outline-none transition-colors"
            style="background-color: var(--bg-tertiary); color: var(--text-primary); border: 1px solid var(--border-color);"
            :disabled="loading"
          />
        </div>
        
        <div>
          <label class="block text-xs font-medium mb-1.5" style="color: var(--text-muted);">Password</label>
          <input
            v-model="password"
            type="password"
            placeholder="••••••••"
            class="w-full px-3 py-2 rounded-lg text-sm outline-none transition-colors"
            style="background-color: var(--bg-tertiary); color: var(--text-primary); border: 1px solid var(--border-color);"
            :disabled="loading"
          />
        </div>
        
        <button
          type="submit"
          class="w-full py-2.5 rounded-lg text-sm font-medium transition-opacity"
          style="background-color: var(--text-primary); color: var(--bg-primary);"
          :disabled="loading"
          :class="{ 'opacity-50 cursor-not-allowed': loading }"
        >
          {{ loading ? 'Logging in...' : 'Login' }}
        </button>
      </form>
    </div>
  </div>
</template>
