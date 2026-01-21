<script setup>
import { ref, inject, watch } from 'vue'
import { saveProject, deleteProject } from '@/data/api'

const props = defineProps({
  project: { type: Object, required: true }
})

const emit = defineEmits(['updated', 'deleted'])

const editMode = inject('editMode', ref(false))
const isEditing = ref(false)
const saving = ref(false)

const localData = ref({ ...props.project })

watch(() => props.project, (newVal) => {
  localData.value = { ...newVal }
}, { deep: true })

function truncate(text, length = 100) {
  if (!text) return ''
  return text.length > length ? text.slice(0, length) + '...' : text
}

function startEditing(e) {
  if (!editMode.value) return
  e.stopPropagation()
  isEditing.value = true
}

async function save() {
  saving.value = true
  try {
    await saveProject(props.project.name, {
      title: localData.value.title,
      slug: localData.value.slug,
      date: localData.value.date,
      category: localData.value.category,
      description: localData.value.description,
      link: localData.value.link,
      cover_image: localData.value.cover_image
    })
    emit('updated', localData.value)
    isEditing.value = false
  } catch (e) {
    console.error('Failed to save project:', e)
  } finally {
    saving.value = false
  }
}

function cancel() {
  localData.value = { ...props.project }
  isEditing.value = false
}

async function remove() {
  if (!confirm('Are you sure you want to delete this project?')) return
  
  saving.value = true
  try {
    await deleteProject(props.project.name)
    emit('deleted', props.project.name)
  } catch (e) {
    console.error('Failed to delete project:', e)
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
          placeholder="Project title"
        />
      </div>
      <div>
        <label class="text-xs font-medium mb-1 block" style="color: var(--text-muted);">Slug</label>
        <input
          v-model="localData.slug"
          type="text"
          class="w-full px-3 py-2 rounded-lg text-sm"
          style="background-color: var(--bg-tertiary); color: var(--text-primary); border: 1px solid var(--border-color);"
          placeholder="project-slug"
        />
      </div>
    </div>
    
    <div class="grid grid-cols-1 sm:grid-cols-2 gap-3">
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
        <label class="text-xs font-medium mb-1 block" style="color: var(--text-muted);">Category</label>
        <input
          v-model="localData.category"
          type="text"
          class="w-full px-3 py-2 rounded-lg text-sm"
          style="background-color: var(--bg-tertiary); color: var(--text-primary); border: 1px solid var(--border-color);"
          placeholder="e.g. Web Development"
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
        placeholder="Project description..."
      />
    </div>
    
    <div class="grid grid-cols-1 sm:grid-cols-2 gap-3">
      <div>
        <label class="text-xs font-medium mb-1 block" style="color: var(--text-muted);">Link</label>
        <input
          v-model="localData.link"
          type="url"
          class="w-full px-3 py-2 rounded-lg text-sm"
          style="background-color: var(--bg-tertiary); color: var(--text-primary); border: 1px solid var(--border-color);"
          placeholder="https://..."
        />
      </div>
      <div>
        <label class="text-xs font-medium mb-1 block" style="color: var(--text-muted);">Cover Image URL</label>
        <input
          v-model="localData.cover_image"
          type="text"
          class="w-full px-3 py-2 rounded-lg text-sm"
          style="background-color: var(--bg-tertiary); color: var(--text-primary); border: 1px solid var(--border-color);"
          placeholder="/files/image.jpg"
        />
      </div>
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
        v-if="project.cover_image"
        :src="project.cover_image"
        :alt="project.title"
        class="w-12 h-12 rounded-lg object-cover flex-shrink-0"
      />
      <div 
        v-else 
        class="w-12 h-12 rounded-lg flex items-center justify-center text-sm font-bold flex-shrink-0"
        style="background-color: var(--bg-tertiary); color: var(--text-muted);"
      >
        {{ project.title?.charAt(0) }}
      </div>
      <div class="flex-1 min-w-0">
        <div class="flex flex-wrap items-center gap-2 mb-1">
          <h3 class="text-sm font-medium" style="color: var(--text-primary);">{{ project.title }}</h3>
          <span 
            v-if="project.category" 
            class="px-1.5 py-0.5 rounded text-[10px]"
            style="background-color: var(--bg-tertiary); color: var(--text-muted);"
          >
            {{ project.category }}
          </span>
          <span 
            v-if="editMode" 
            class="px-1.5 py-0.5 rounded text-[10px] ml-auto"
            style="background-color: var(--bg-tertiary); color: var(--text-muted);"
          >
            Click to edit
          </span>
        </div>
        <p 
          v-if="project.description" 
          class="text-xs mb-1 line-clamp-2" 
          style="color: var(--text-secondary);"
        >
          {{ truncate(project.description, 120) }}
        </p>
        <p v-if="project.date" class="text-[10px]" style="color: var(--text-muted);">
          {{ new Date(project.date).toLocaleDateString() }}
        </p>
      </div>
    </div>
  </button>
</template>
