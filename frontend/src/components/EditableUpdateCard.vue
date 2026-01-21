<script setup>
import { ref, inject, watch } from 'vue'
import { saveUpdate, deleteUpdate } from '@/data/api'

const props = defineProps({
  index: { type: Number, required: true },
  title: { type: String, default: '' },
  content: { type: String, default: '' },
  date: { type: String, default: '' },
  icon: { type: String, default: '' },
  url: { type: String, default: '' },
  isExternal: { type: Boolean, default: false }
})

const emit = defineEmits(['updated', 'deleted'])

const editMode = inject('editMode', ref(false))
const isEditing = ref(false)
const saving = ref(false)

const localData = ref({
  title: props.title,
  content: props.content,
  date: props.date,
  icon: props.icon,
  url: props.url,
  is_external: props.isExternal ? 1 : 0
})

watch(() => props, (newProps) => {
  localData.value = {
    title: newProps.title,
    content: newProps.content,
    date: newProps.date,
    icon: newProps.icon,
    url: newProps.url,
    is_external: newProps.isExternal ? 1 : 0
  }
}, { deep: true })

function formatDate(dateStr) {
  if (!dateStr) return ''
  return new Date(dateStr).toLocaleDateString('en-US', {
    month: 'short',
    day: 'numeric',
    year: 'numeric'
  })
}

function startEditing() {
  if (!editMode.value) return
  isEditing.value = true
}

async function save() {
  saving.value = true
  try {
    await saveUpdate(props.index, localData.value)
    emit('updated', localData.value)
    isEditing.value = false
  } catch (e) {
    console.error('Failed to save update:', e)
  } finally {
    saving.value = false
  }
}

function cancel() {
  localData.value = {
    title: props.title,
    content: props.content,
    date: props.date,
    icon: props.icon,
    url: props.url,
    is_external: props.isExternal ? 1 : 0
  }
  isEditing.value = false
}

async function remove() {
  if (!confirm('Are you sure you want to delete this update?')) return
  
  saving.value = true
  try {
    await deleteUpdate(props.index)
    emit('deleted', props.index)
  } catch (e) {
    console.error('Failed to delete update:', e)
  } finally {
    saving.value = false
  }
}
</script>

<template>
  <!-- Editing Form -->
  <div v-if="isEditing" class="card p-4 space-y-3">
    <div>
      <label class="text-xs font-medium mb-1 block" style="color: var(--text-muted);">Title</label>
      <input
        v-model="localData.title"
        type="text"
        class="w-full px-3 py-2 rounded-lg text-sm"
        style="background-color: var(--bg-tertiary); color: var(--text-primary); border: 1px solid var(--border-color);"
        placeholder="Update title"
      />
    </div>
    
    <div>
      <label class="text-xs font-medium mb-1 block" style="color: var(--text-muted);">Content</label>
      <textarea
        v-model="localData.content"
        class="w-full px-3 py-2 rounded-lg text-sm min-h-[80px] resize-y"
        style="background-color: var(--bg-tertiary); color: var(--text-primary); border: 1px solid var(--border-color);"
        placeholder="Update content"
      ></textarea>
    </div>
    
    <div class="grid grid-cols-2 gap-3">
      <div>
        <label class="text-xs font-medium mb-1 block" style="color: var(--text-muted);">Date</label>
        <input
          v-model="localData.date"
          type="date"
          class="w-full px-3 py-2 rounded-lg text-sm"
          style="background-color: var(--bg-tertiary); color: var(--text-primary); border: 1px solid var(--border-color);"
        />
      </div>
      <div>
        <label class="text-xs font-medium mb-1 block" style="color: var(--text-muted);">URL (optional)</label>
        <input
          v-model="localData.url"
          type="url"
          class="w-full px-3 py-2 rounded-lg text-sm"
          style="background-color: var(--bg-tertiary); color: var(--text-primary); border: 1px solid var(--border-color);"
          placeholder="https://..."
        />
      </div>
    </div>
    
    <div class="flex items-center gap-2">
      <input type="checkbox" v-model="localData.is_external" :true-value="1" :false-value="0" id="external-link" />
      <label for="external-link" class="text-xs" style="color: var(--text-secondary);">External link (opens in new tab)</label>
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
  <div 
    v-else
    class="card p-4"
    :class="{ 'cursor-pointer hover:border-[var(--text-muted)]': editMode }"
    @click="startEditing"
  >
    <div class="flex gap-3">
      <div v-if="icon" class="flex-shrink-0">
        <img :src="icon" alt="" class="w-10 h-10 rounded-lg object-cover" />
      </div>
      <div class="flex-1 min-w-0">
        <div class="flex items-start justify-between gap-2">
          <h3 class="text-sm font-medium leading-tight" style="color: var(--text-primary);">
            {{ title }}
          </h3>
          <span v-if="editMode" class="flex-shrink-0 text-[10px] px-1.5 py-0.5 rounded" style="background-color: var(--bg-tertiary); color: var(--text-muted);">
            Click to edit
          </span>
          <span v-else-if="url" class="flex-shrink-0" style="color: var(--text-muted);">
            <svg v-if="isExternal" class="w-3.5 h-3.5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M10 6H6a2 2 0 00-2 2v10a2 2 0 002 2h10a2 2 0 002-2v-4M14 4h6m0 0v6m0-6L10 14" />
            </svg>
            <svg v-else class="w-3.5 h-3.5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 5l7 7-7 7" />
            </svg>
          </span>
        </div>
        <div 
          v-if="content" 
          class="text-xs mt-1 prose-content line-clamp-3"
          style="color: var(--text-secondary);"
          v-html="content"
        ></div>
        <p class="text-xs mt-2" style="color: var(--text-muted);">
          {{ formatDate(date) }}
        </p>
      </div>
    </div>
  </div>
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
