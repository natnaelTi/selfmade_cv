<script setup>
import { ref, inject, watch } from 'vue'
import { saveReadingListEntry, deleteReadingListEntry } from '@/data/api'

const props = defineProps({
  entry: { type: Object, required: true }
})

const emit = defineEmits(['updated', 'deleted'])

const editMode = inject('editMode', ref(false))
const isEditing = ref(false)
const saving = ref(false)

const localData = ref({ ...props.entry })

watch(() => props.entry, (newVal) => {
  localData.value = { ...newVal }
}, { deep: true })

function truncateText(text, maxLength = 100) {
  if (!text) return ''
  return text.length > maxLength ? text.substring(0, maxLength) + '...' : text
}

function startEditing(e) {
  if (!editMode.value) {
    if (props.entry.url) {
      window.open(props.entry.url, '_blank')
    }
    return
  }
  e.stopPropagation()
  isEditing.value = true
}

async function save() {
  saving.value = true
  try {
    await saveReadingListEntry(props.entry.name, {
      title: localData.value.title,
      author: localData.value.author,
      url: localData.value.url,
      category: localData.value.category,
      image: localData.value.image,
      notes: localData.value.notes
    })
    emit('updated', localData.value)
    isEditing.value = false
  } catch (e) {
    console.error('Failed to save reading list entry:', e)
  } finally {
    saving.value = false
  }
}

function cancel() {
  localData.value = { ...props.entry }
  isEditing.value = false
}

async function remove() {
  if (!confirm('Are you sure you want to delete this reading list entry?')) return
  
  saving.value = true
  try {
    await deleteReadingListEntry(props.entry.name)
    emit('deleted', props.entry.name)
  } catch (e) {
    console.error('Failed to delete reading list entry:', e)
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
        <label class="text-xs font-medium mb-1 block" style="color: var(--text-muted);">Title</label>
        <input
          v-model="localData.title"
          type="text"
          class="w-full px-3 py-2 rounded-lg text-sm"
          style="background-color: var(--bg-tertiary); color: var(--text-primary); border: 1px solid var(--border-color);"
          placeholder="Entry title"
        />
      </div>
      <div>
        <label class="text-xs font-medium mb-1 block" style="color: var(--text-muted);">Author</label>
        <input
          v-model="localData.author"
          type="text"
          class="w-full px-3 py-2 rounded-lg text-sm"
          style="background-color: var(--bg-tertiary); color: var(--text-primary); border: 1px solid var(--border-color);"
          placeholder="Author name"
        />
      </div>
    </div>
    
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
    
    <div class="grid grid-cols-1 sm:grid-cols-2 gap-3">
      <div>
        <label class="text-xs font-medium mb-1 block" style="color: var(--text-muted);">Category</label>
        <input
          v-model="localData.category"
          type="text"
          class="w-full px-3 py-2 rounded-lg text-sm"
          style="background-color: var(--bg-tertiary); color: var(--text-primary); border: 1px solid var(--border-color);"
          placeholder="e.g., Technology, Business"
        />
      </div>
      <div>
        <label class="text-xs font-medium mb-1 block" style="color: var(--text-muted);">Image URL</label>
        <input
          v-model="localData.image"
          type="text"
          class="w-full px-3 py-2 rounded-lg text-sm"
          style="background-color: var(--bg-tertiary); color: var(--text-primary); border: 1px solid var(--border-color);"
          placeholder="https://example.com/image.jpg"
        />
      </div>
    </div>
    
    <div>
      <label class="text-xs font-medium mb-1 block" style="color: var(--text-muted);">Notes</label>
      <textarea
        v-model="localData.notes"
        rows="3"
        class="w-full px-3 py-2 rounded-lg text-sm resize-none"
        style="background-color: var(--bg-tertiary); color: var(--text-primary); border: 1px solid var(--border-color);"
        placeholder="Your notes about this entry..."
      ></textarea>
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
    :class="{ 'hover:border-[var(--text-muted)]': true }"
  >
    <div class="flex items-start gap-3">
      <img 
        v-if="entry.image"
        :src="entry.image"
        :alt="entry.title"
        class="w-10 h-10 rounded-lg object-cover flex-shrink-0"
      />
      <div 
        v-else 
        class="w-10 h-10 rounded-lg flex items-center justify-center text-sm font-bold flex-shrink-0"
        style="background-color: var(--bg-tertiary); color: var(--text-muted);"
      >
        {{ entry.title?.charAt(0) }}
      </div>
      <div class="flex-1 min-w-0">
        <div class="flex flex-wrap items-center gap-2 mb-1">
          <h3 class="text-sm font-medium" style="color: var(--text-primary);">{{ entry.title }}</h3>
          <span 
            v-if="entry.category" 
            class="px-1.5 py-0.5 rounded text-[10px]"
            style="background-color: var(--bg-tertiary); color: var(--text-muted);"
          >
            {{ entry.category }}
          </span>
          <svg 
            v-if="entry.url && !editMode"
            class="w-3 h-3 ml-1"
            style="color: var(--text-muted);"
            fill="none" 
            stroke="currentColor" 
            viewBox="0 0 24 24"
          >
            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M10 6H6a2 2 0 00-2 2v10a2 2 0 002 2h10a2 2 0 002-2v-4M14 4h6m0 0v6m0-6L10 14" />
          </svg>
          <span 
            v-if="editMode" 
            class="px-1.5 py-0.5 rounded text-[10px] ml-auto"
            style="background-color: var(--bg-tertiary); color: var(--text-muted);"
          >
            Click to edit
          </span>
        </div>
        <p v-if="entry.author" class="text-[10px] mb-1" style="color: var(--text-muted);">by {{ entry.author }}</p>
        <p v-if="entry.notes" class="text-xs" style="color: var(--text-secondary);">
          {{ truncateText(entry.notes) }}
        </p>
      </div>
    </div>
  </button>
</template>
