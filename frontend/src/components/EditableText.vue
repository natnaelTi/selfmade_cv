<script setup>
import { ref, watch, inject, computed } from 'vue'

const props = defineProps({
  modelValue: { type: String, default: '' },
  tag: { type: String, default: 'span' },
  multiline: { type: Boolean, default: false },
  placeholder: { type: String, default: 'Click to edit...' },
  inputClass: { type: String, default: '' },
  displayClass: { type: String, default: '' }
})

const emit = defineEmits(['update:modelValue', 'save'])

const editMode = inject('editMode', ref(false))
const isEditing = ref(false)
const localValue = ref(props.modelValue)
const inputRef = ref(null)

watch(() => props.modelValue, (newVal) => {
  localValue.value = newVal
})

const isEmpty = computed(() => !localValue.value || localValue.value.trim() === '')

function startEditing() {
  if (!editMode.value) return
  isEditing.value = true
  setTimeout(() => {
    if (inputRef.value) {
      inputRef.value.focus()
      if (inputRef.value.select) {
        inputRef.value.select()
      }
    }
  }, 0)
}

function finishEditing() {
  isEditing.value = false
  if (localValue.value !== props.modelValue) {
    emit('update:modelValue', localValue.value)
    emit('save', localValue.value)
  }
}

function handleKeydown(e) {
  if (e.key === 'Enter' && !props.multiline) {
    e.preventDefault()
    finishEditing()
  }
  if (e.key === 'Escape') {
    localValue.value = props.modelValue
    isEditing.value = false
  }
}
</script>

<template>
  <component 
    :is="tag" 
    class="editable-text"
    :class="[
      displayClass,
      { 
        'editable-text--edit-mode': editMode,
        'editable-text--empty': isEmpty && editMode
      }
    ]"
  >
    <!-- Editing mode -->
    <textarea
      v-if="isEditing && multiline"
      ref="inputRef"
      v-model="localValue"
      @blur="finishEditing"
      @keydown="handleKeydown"
      class="editable-text__input editable-text__input--multiline"
      :class="inputClass"
      :placeholder="placeholder"
    />
    <input
      v-else-if="isEditing"
      ref="inputRef"
      v-model="localValue"
      @blur="finishEditing"
      @keydown="handleKeydown"
      class="editable-text__input"
      :class="inputClass"
      :placeholder="placeholder"
      type="text"
    />
    
    <!-- Display mode -->
    <span 
      v-else 
      @click="startEditing"
      class="editable-text__display"
      :class="{ 'editable-text__display--clickable': editMode }"
    >
      {{ localValue || (editMode ? placeholder : '') }}
    </span>
  </component>
</template>

<style scoped>
.editable-text {
  position: relative;
}

.editable-text--edit-mode .editable-text__display--clickable {
  cursor: text;
  border-radius: 2px;
  transition: background-color 0.15s;
}

.editable-text--edit-mode .editable-text__display--clickable:hover {
  background-color: var(--bg-tertiary);
}

.editable-text--empty .editable-text__display {
  color: var(--text-muted);
  font-style: italic;
}

.editable-text__input {
  width: 100%;
  background-color: var(--bg-tertiary);
  color: var(--text-primary);
  border: 1px solid var(--border-color);
  border-radius: 4px;
  padding: 0.25rem 0.5rem;
  font: inherit;
  outline: none;
}

.editable-text__input:focus {
  border-color: var(--text-muted);
}

.editable-text__input--multiline {
  min-height: 4rem;
  resize: vertical;
}
</style>
