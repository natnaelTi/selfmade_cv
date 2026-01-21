<script setup>
import { ref, inject, watch } from 'vue'
import { saveCareer, deleteCareer } from '@/data/api'
import RichTextEditor from './RichTextEditor.vue'

const props = defineProps({
  career: { type: Object, required: true }
})

const emit = defineEmits(['updated', 'deleted', 'view'])

const editMode = inject('editMode', ref(false))
const isEditing = ref(false)
const saving = ref(false)

const localData = ref({ ...props.career })

watch(() => props.career, (newVal) => {
  localData.value = { ...newVal }
}, { deep: true })

function formatDateRange(start, end, isCurrent) {
  const startYear = start ? new Date(start).getFullYear() : ''
  const endYear = end ? new Date(end).getFullYear() : (isCurrent ? 'Present' : '')
  return `${startYear} - ${endYear}`
}

function startEditing(e) {
  if (!editMode.value) {
    emit('view')
    return
  }
  e.stopPropagation()
  isEditing.value = true
}

async function save() {
  saving.value = true
  try {
    await saveCareer(props.career.name, {
      company: localData.value.company,
      role: localData.value.role,
      start_date: localData.value.start_date,
      end_date: localData.value.end_date,
      is_current: localData.value.is_current ? 1 : 0,
      location: localData.value.location,
      summary: localData.value.summary,
      responsibilities: localData.value.responsibilities,
      achievements: localData.value.achievements,
      contributions: localData.value.contributions,
      company_url: localData.value.company_url
    })
    emit('updated', localData.value)
    isEditing.value = false
  } catch (e) {
    console.error('Failed to save career:', e)
  } finally {
    saving.value = false
  }
}

function cancel() {
  localData.value = { ...props.career }
  isEditing.value = false
}

async function remove() {
  if (!confirm('Are you sure you want to delete this career experience?')) return
  
  saving.value = true
  try {
    await deleteCareer(props.career.name)
    emit('deleted', props.career.name)
  } catch (e) {
    console.error('Failed to delete career:', e)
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
        <label class="text-xs font-medium mb-1 block" style="color: var(--text-muted);">Company</label>
        <input
          v-model="localData.company"
          type="text"
          class="w-full px-3 py-2 rounded-lg text-sm"
          style="background-color: var(--bg-tertiary); color: var(--text-primary); border: 1px solid var(--border-color);"
          placeholder="Company name"
        />
      </div>
      <div>
        <label class="text-xs font-medium mb-1 block" style="color: var(--text-muted);">Role</label>
        <input
          v-model="localData.role"
          type="text"
          class="w-full px-3 py-2 rounded-lg text-sm"
          style="background-color: var(--bg-tertiary); color: var(--text-primary); border: 1px solid var(--border-color);"
          placeholder="Job title"
        />
      </div>
    </div>
    
    <div class="grid grid-cols-1 sm:grid-cols-3 gap-3">
      <div>
        <label class="text-xs font-medium mb-1 block" style="color: var(--text-muted);">Start Date</label>
        <input
          v-model="localData.start_date"
          type="date"
          class="w-full px-3 py-2 rounded-lg text-sm"
          style="background-color: var(--bg-tertiary); color: var(--text-primary); border: 1px solid var(--border-color);"
        />
      </div>
      <div>
        <label class="text-xs font-medium mb-1 block" style="color: var(--text-muted);">End Date</label>
        <input
          v-model="localData.end_date"
          type="date"
          class="w-full px-3 py-2 rounded-lg text-sm"
          style="background-color: var(--bg-tertiary); color: var(--text-primary); border: 1px solid var(--border-color);"
          :disabled="localData.is_current"
        />
      </div>
      <div class="flex items-end pb-2">
        <label class="flex items-center gap-2">
          <input type="checkbox" v-model="localData.is_current" />
          <span class="text-xs" style="color: var(--text-secondary);">Current position</span>
        </label>
      </div>
    </div>
    
    <div class="grid grid-cols-1 sm:grid-cols-2 gap-3">
      <div>
        <label class="text-xs font-medium mb-1 block" style="color: var(--text-muted);">Location</label>
        <input
          v-model="localData.location"
          type="text"
          class="w-full px-3 py-2 rounded-lg text-sm"
          style="background-color: var(--bg-tertiary); color: var(--text-primary); border: 1px solid var(--border-color);"
          placeholder="City, Country"
        />
      </div>
      <div>
        <label class="text-xs font-medium mb-1 block" style="color: var(--text-muted);">Company URL</label>
        <input
          v-model="localData.company_url"
          type="url"
          class="w-full px-3 py-2 rounded-lg text-sm"
          style="background-color: var(--bg-tertiary); color: var(--text-primary); border: 1px solid var(--border-color);"
          placeholder="https://..."
        />
      </div>
    </div>
    
    <div>
      <label class="text-xs font-medium mb-1 block" style="color: var(--text-muted);">Summary</label>
      <RichTextEditor
        v-model="localData.summary"
        placeholder="Brief description of your role..."
      />
    </div>
    
    <div>
      <label class="text-xs font-medium mb-1 block" style="color: var(--text-muted);">Responsibilities</label>
      <RichTextEditor
        v-model="localData.responsibilities"
        placeholder="Key responsibilities..."
      />
    </div>
    
    <div>
      <label class="text-xs font-medium mb-1 block" style="color: var(--text-muted);">Achievements</label>
      <RichTextEditor
        v-model="localData.achievements"
        placeholder="Notable achievements..."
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
    :class="{ 'hover:border-[var(--text-muted)]': true }"
  >
    <div class="flex items-start gap-3">
      <img 
        v-if="career.company_logo"
        :src="career.company_logo"
        :alt="career.company"
        class="w-10 h-10 rounded-lg object-cover flex-shrink-0"
      />
      <div 
        v-else 
        class="w-10 h-10 rounded-lg flex items-center justify-center text-sm font-bold flex-shrink-0"
        style="background-color: var(--bg-tertiary); color: var(--text-muted);"
      >
        {{ career.company?.charAt(0) }}
      </div>
      <div class="flex-1 min-w-0">
        <!-- Mobile date -->
        <p class="text-[10px] mb-1 sm:hidden" style="color: var(--text-muted);">
          {{ formatDateRange(career.start_date, career.end_date, career.is_current) }}
        </p>
        <div class="flex flex-wrap items-center gap-2 mb-1">
          <h3 class="text-sm font-medium" style="color: var(--text-primary);">{{ career.role }}</h3>
          <span 
            v-if="career.is_current" 
            class="px-1.5 py-0.5 rounded text-[10px]"
            style="background-color: var(--bg-tertiary); color: var(--text-muted);"
          >
            Current
          </span>
          <span 
            v-if="editMode" 
            class="px-1.5 py-0.5 rounded text-[10px] ml-auto"
            style="background-color: var(--bg-tertiary); color: var(--text-muted);"
          >
            Click to edit
          </span>
        </div>
        <p class="text-xs mb-1" style="color: var(--text-secondary);">{{ career.company }}</p>
        <p v-if="career.location" class="text-[10px]" style="color: var(--text-muted);">{{ career.location }}</p>
      </div>
    </div>
  </button>
</template>
