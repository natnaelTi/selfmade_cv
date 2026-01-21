<script setup>
import { ref, inject, watch } from 'vue'
import { saveNewsletter, deleteNewsletter } from '@/data/api'

const props = defineProps({
  newsletter: { type: Object, required: true }
})

const emit = defineEmits(['updated', 'deleted'])

const editMode = inject('editMode', ref(false))
const isEditing = ref(false)
const saving = ref(false)

const localData = ref({ ...props.newsletter })

watch(() => props.newsletter, (newVal) => {
  localData.value = { ...newVal }
}, { deep: true })

function startEditing(e) {
  if (!editMode.value) return
  e.stopPropagation()
  isEditing.value = true
}

async function save() {
  saving.value = true
  try {
    await saveNewsletter(props.newsletter.name, {
      newsletter_name: localData.value.newsletter_name,
      url: localData.value.url,
      description: localData.value.description,
      logo: localData.value.logo,
      category: localData.value.category
    })
    emit('updated', localData.value)
    isEditing.value = false
  } catch (e) {
    console.error('Failed to save newsletter:', e)
  } finally {
    saving.value = false
  }
}

function cancel() {
  localData.value = { ...props.newsletter }
  isEditing.value = false
}

async function remove() {
  if (!confirm('Are you sure you want to delete this newsletter?')) return
  
  saving.value = true
  try {
    await deleteNewsletter(props.newsletter.name)
    emit('deleted', props.newsletter.name)
  } catch (e) {
    console.error('Failed to delete newsletter:', e)
  } finally {
    saving.value = false
  }
}
</script>

<template>
  <!-- Editing Form -->
  <div v-if="isEditing" class="card p-4 space-y-4">
    <div class="grid grid-cols-1 sm:grid-cols-2 gap-3">
      <div>
        <label class="text-xs font-medium mb-1 block" style="color: var(--text-muted);">Newsletter Name</label>
        <input
          v-model="localData.newsletter_name"
          type="text"
          class="w-full px-3 py-2 rounded-lg text-sm"
          style="background-color: var(--bg-tertiary); color: var(--text-primary); border: 1px solid var(--border-color);"
          placeholder="Newsletter name"
        />
      </div>
      <div>
        <label class="text-xs font-medium mb-1 block" style="color: var(--text-muted);">Category</label>
        <input
          v-model="localData.category"
          type="text"
          class="w-full px-3 py-2 rounded-lg text-sm"
          style="background-color: var(--bg-tertiary); color: var(--text-primary); border: 1px solid var(--border-color);"
          placeholder="e.g. Technology, Business"
        />
      </div>
    </div>
    
    <div class="grid grid-cols-1 sm:grid-cols-2 gap-3">
      <div>
        <label class="text-xs font-medium mb-1 block" style="color: var(--text-muted);">URL</label>
        <input
          v-model="localData.url"
          type="url"
          class="w-full px-3 py-2 rounded-lg text-sm"
          style="background-color: var(--bg-tertiary); color: var(--text-primary); border: 1px solid var(--border-color);"
          placeholder="https://..."
        />
      </div>
      <div>
        <label class="text-xs font-medium mb-1 block" style="color: var(--text-muted);">Logo URL</label>
        <input
          v-model="localData.logo"
          type="text"
          class="w-full px-3 py-2 rounded-lg text-sm"
          style="background-color: var(--bg-tertiary); color: var(--text-primary); border: 1px solid var(--border-color);"
          placeholder="https://example.com/logo.png"
        />
      </div>
    </div>
    
    <div>
      <label class="text-xs font-medium mb-1 block" style="color: var(--text-muted);">Description</label>
      <textarea
        v-model="localData.description"
        rows="3"
        class="w-full px-3 py-2 rounded-lg text-sm resize-none"
        style="background-color: var(--bg-tertiary); color: var(--text-primary); border: 1px solid var(--border-color);"
        placeholder="Brief description of the newsletter..."
      />
    </div>
    
    <div class="flex items-center gap-2 pt-2">
      <button
        @click="save"
        :disabled="saving"
        class="px-3 py-1.5 rounded-lg text-xs font-medium"
        style="background-color: var(--text-primary); color: var(--bg-primary);"
      >
        {{ saving ? 'Saving...' : 'Save' }}
      </button>
      <button
        @click="cancel"
        :disabled="saving"
        class="px-3 py-1.5 rounded-lg text-xs font-medium"
        style="background-color: var(--bg-tertiary); color: var(--text-secondary);"
      >
        Cancel
      </button>
      <button
        @click="remove"
        :disabled="saving"
        class="px-3 py-1.5 rounded-lg text-xs font-medium ml-auto"
        style="color: #ef4444;"
      >
        Delete
      </button>
    </div>
  </div>
  
  <!-- Display Card -->
  <button
    v-else
    @click="startEditing"
    class="w-full text-left card p-3 transition-colors"
    :class="{ 'hover:border-[var(--text-muted)]': editMode }"
  >
    <div class="flex items-start gap-3">
      <img 
        v-if="newsletter.logo"
        :src="newsletter.logo"
        :alt="newsletter.newsletter_name"
        class="w-10 h-10 rounded-lg object-cover flex-shrink-0"
      />
      <div 
        v-else 
        class="w-10 h-10 rounded-lg flex items-center justify-center text-sm font-bold flex-shrink-0"
        style="background-color: var(--bg-tertiary); color: var(--text-muted);"
      >
        {{ newsletter.newsletter_name?.charAt(0) }}
      </div>
      <div class="flex-1 min-w-0">
        <div class="flex flex-wrap items-center gap-2 mb-1">
          <h3 class="text-sm font-medium" style="color: var(--text-primary);">{{ newsletter.newsletter_name }}</h3>
          <a
            v-if="newsletter.url && !editMode"
            :href="newsletter.url"
            target="_blank"
            rel="noopener noreferrer"
            @click.stop
            class="text-xs hover:underline"
            style="color: var(--text-muted);"
          >
            <svg xmlns="http://www.w3.org/2000/svg" class="w-3.5 h-3.5" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
              <path d="M18 13v6a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h6"></path>
              <polyline points="15 3 21 3 21 9"></polyline>
              <line x1="10" y1="14" x2="21" y2="3"></line>
            </svg>
          </a>
          <span 
            v-if="newsletter.category" 
            class="px-1.5 py-0.5 rounded text-[10px]"
            style="background-color: var(--bg-tertiary); color: var(--text-muted);"
          >
            {{ newsletter.category }}
          </span>
          <span 
            v-if="editMode" 
            class="px-1.5 py-0.5 rounded text-[10px] ml-auto"
            style="background-color: var(--bg-tertiary); color: var(--text-muted);"
          >
            Click to edit
          </span>
        </div>
        <p v-if="newsletter.description" class="text-xs line-clamp-2" style="color: var(--text-secondary);">
          {{ newsletter.description }}
        </p>
      </div>
    </div>
  </button>
</template>
