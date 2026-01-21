<script setup>
import { ref, inject, watch } from 'vue'
import { saveEducation, deleteEducation } from '@/data/api'
import RichTextEditor from './RichTextEditor.vue'

const props = defineProps({
  education: { type: Object, required: true }
})

const emit = defineEmits(['updated', 'deleted', 'view'])

const editMode = inject('editMode', ref(false))
const isEditing = ref(false)
const saving = ref(false)

const localData = ref({ ...props.education })

watch(() => props.education, (newVal) => {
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
    await saveEducation(props.education.name, {
      institution: localData.value.institution,
      degree: localData.value.degree,
      field_of_study: localData.value.field_of_study,
      start_date: localData.value.start_date,
      end_date: localData.value.end_date,
      is_current: localData.value.is_current ? 1 : 0,
      location: localData.value.location,
      description: localData.value.description,
      grade: localData.value.grade,
      activities: localData.value.activities,
      institution_url: localData.value.institution_url
    })
    emit('updated', localData.value)
    isEditing.value = false
  } catch (e) {
    console.error('Failed to save education:', e)
  } finally {
    saving.value = false
  }
}

function cancel() {
  localData.value = { ...props.education }
  isEditing.value = false
}

async function remove() {
  if (!confirm('Are you sure you want to delete this education entry?')) return
  
  saving.value = true
  try {
    await deleteEducation(props.education.name)
    emit('deleted', props.education.name)
  } catch (e) {
    console.error('Failed to delete education:', e)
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
        <label class="text-xs font-medium mb-1 block" style="color: var(--text-muted);">Institution</label>
        <input
          v-model="localData.institution"
          type="text"
          class="w-full px-3 py-2 rounded-lg text-sm"
          style="background-color: var(--bg-tertiary); color: var(--text-primary); border: 1px solid var(--border-color);"
          placeholder="University or school name"
        />
      </div>
      <div>
        <label class="text-xs font-medium mb-1 block" style="color: var(--text-muted);">Degree</label>
        <input
          v-model="localData.degree"
          type="text"
          class="w-full px-3 py-2 rounded-lg text-sm"
          style="background-color: var(--bg-tertiary); color: var(--text-primary); border: 1px solid var(--border-color);"
          placeholder="e.g., Bachelor of Science"
        />
      </div>
    </div>
    
    <div class="grid grid-cols-1 sm:grid-cols-2 gap-3">
      <div>
        <label class="text-xs font-medium mb-1 block" style="color: var(--text-muted);">Field of Study</label>
        <input
          v-model="localData.field_of_study"
          type="text"
          class="w-full px-3 py-2 rounded-lg text-sm"
          style="background-color: var(--bg-tertiary); color: var(--text-primary); border: 1px solid var(--border-color);"
          placeholder="e.g., Computer Science"
        />
      </div>
      <div>
        <label class="text-xs font-medium mb-1 block" style="color: var(--text-muted);">Grade/GPA</label>
        <input
          v-model="localData.grade"
          type="text"
          class="w-full px-3 py-2 rounded-lg text-sm"
          style="background-color: var(--bg-tertiary); color: var(--text-primary); border: 1px solid var(--border-color);"
          placeholder="e.g., 3.8/4.0"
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
          <span class="text-xs" style="color: var(--text-secondary);">Currently studying</span>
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
        <label class="text-xs font-medium mb-1 block" style="color: var(--text-muted);">Institution URL</label>
        <input
          v-model="localData.institution_url"
          type="url"
          class="w-full px-3 py-2 rounded-lg text-sm"
          style="background-color: var(--bg-tertiary); color: var(--text-primary); border: 1px solid var(--border-color);"
          placeholder="https://..."
        />
      </div>
    </div>
    
    <div>
      <label class="text-xs font-medium mb-1 block" style="color: var(--text-muted);">Description</label>
      <RichTextEditor
        v-model="localData.description"
        placeholder="Brief description of your studies..."
      />
    </div>
    
    <div>
      <label class="text-xs font-medium mb-1 block" style="color: var(--text-muted);">Activities & Societies</label>
      <RichTextEditor
        v-model="localData.activities"
        placeholder="Clubs, organizations, activities..."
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
        v-if="education.institution_logo"
        :src="education.institution_logo"
        :alt="education.institution"
        class="w-10 h-10 rounded-lg object-cover flex-shrink-0"
      />
      <div 
        v-else 
        class="w-10 h-10 rounded-lg flex items-center justify-center text-sm font-bold flex-shrink-0"
        style="background-color: var(--bg-tertiary); color: var(--text-muted);"
      >
        {{ education.institution?.charAt(0) }}
      </div>
      <div class="flex-1 min-w-0">
        <!-- Mobile date -->
        <p class="text-[10px] mb-1 sm:hidden" style="color: var(--text-muted);">
          {{ formatDateRange(education.start_date, education.end_date, education.is_current) }}
        </p>
        <div class="flex flex-wrap items-center gap-2 mb-1">
          <h3 class="text-sm font-medium" style="color: var(--text-primary);">{{ education.degree }}</h3>
          <span 
            v-if="education.is_current" 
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
        <p class="text-xs mb-1" style="color: var(--text-secondary);">{{ education.institution }}</p>
        <p v-if="education.field_of_study" class="text-[10px]" style="color: var(--text-muted);">{{ education.field_of_study }}</p>
      </div>
    </div>
  </button>
</template>
