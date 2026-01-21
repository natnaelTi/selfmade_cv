<script setup>
import { ref, inject, watch } from 'vue'
import { saveBlogPost, deleteBlogPost } from '@/data/api'
import RichTextEditor from './RichTextEditor.vue'

const props = defineProps({
  post: { type: Object, required: true }
})

const emit = defineEmits(['updated', 'deleted'])

const editMode = inject('editMode', ref(false))
const isEditing = ref(false)
const saving = ref(false)

const localData = ref({ ...props.post })

watch(() => props.post, (newVal) => {
  localData.value = { ...newVal }
}, { deep: true })

function formatDate(date) {
  if (!date) return ''
  return new Date(date).toLocaleDateString('en-US', {
    year: 'numeric',
    month: 'long',
    day: 'numeric'
  })
}

function truncateSummary(text, maxLength = 120) {
  if (!text) return ''
  if (text.length <= maxLength) return text
  return text.substring(0, maxLength).trim() + '...'
}

function startEditing(e) {
  if (!editMode.value) return
  e.stopPropagation()
  isEditing.value = true
}

async function save() {
  saving.value = true
  try {
    await saveBlogPost(props.post.name, {
      title: localData.value.title,
      slug: localData.value.slug,
      publish_date: localData.value.publish_date,
      category: localData.value.category,
      thumbnail: localData.value.thumbnail,
      summary: localData.value.summary,
      content: localData.value.content
    })
    emit('updated', localData.value)
    isEditing.value = false
  } catch (e) {
    console.error('Failed to save blog post:', e)
  } finally {
    saving.value = false
  }
}

function cancel() {
  localData.value = { ...props.post }
  isEditing.value = false
}

async function remove() {
  if (!confirm('Are you sure you want to delete this blog post?')) return
  
  saving.value = true
  try {
    await deleteBlogPost(props.post.name)
    emit('deleted', props.post.name)
  } catch (e) {
    console.error('Failed to delete blog post:', e)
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
          placeholder="Post title"
        />
      </div>
      <div>
        <label class="text-xs font-medium mb-1 block" style="color: var(--text-muted);">Slug</label>
        <input
          v-model="localData.slug"
          type="text"
          class="w-full px-3 py-2 rounded-lg text-sm"
          style="background-color: var(--bg-tertiary); color: var(--text-primary); border: 1px solid var(--border-color);"
          placeholder="url-friendly-slug"
        />
      </div>
    </div>
    
    <div class="grid grid-cols-1 sm:grid-cols-2 gap-3">
      <div>
        <label class="text-xs font-medium mb-1 block" style="color: var(--text-muted);">Publish Date</label>
        <input
          v-model="localData.publish_date"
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
          placeholder="Category name"
        />
      </div>
    </div>
    
    <div>
      <label class="text-xs font-medium mb-1 block" style="color: var(--text-muted);">Thumbnail URL</label>
      <input
        v-model="localData.thumbnail"
        type="text"
        class="w-full px-3 py-2 rounded-lg text-sm"
        style="background-color: var(--bg-tertiary); color: var(--text-primary); border: 1px solid var(--border-color);"
        placeholder="https://example.com/image.jpg"
      />
    </div>
    
    <div>
      <label class="text-xs font-medium mb-1 block" style="color: var(--text-muted);">Summary</label>
      <textarea
        v-model="localData.summary"
        rows="3"
        class="w-full px-3 py-2 rounded-lg text-sm resize-none"
        style="background-color: var(--bg-tertiary); color: var(--text-primary); border: 1px solid var(--border-color);"
        placeholder="Brief summary of the post..."
      ></textarea>
    </div>
    
    <div>
      <label class="text-xs font-medium mb-1 block" style="color: var(--text-muted);">Content</label>
      <RichTextEditor
        v-model="localData.content"
        placeholder="Write your blog post content..."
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
        v-if="post.thumbnail"
        :src="post.thumbnail"
        :alt="post.title"
        class="w-12 h-12 rounded-lg object-cover flex-shrink-0"
      />
      <div 
        v-else 
        class="w-12 h-12 rounded-lg flex items-center justify-center text-sm font-bold flex-shrink-0"
        style="background-color: var(--bg-tertiary); color: var(--text-muted);"
      >
        {{ post.title?.charAt(0) }}
      </div>
      <div class="flex-1 min-w-0">
        <div class="flex flex-wrap items-center gap-2 mb-1">
          <h3 class="text-sm font-medium" style="color: var(--text-primary);">{{ post.title }}</h3>
          <span 
            v-if="post.category" 
            class="px-1.5 py-0.5 rounded text-[10px]"
            style="background-color: var(--bg-tertiary); color: var(--text-muted);"
          >
            {{ post.category }}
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
          v-if="post.summary" 
          class="text-xs mb-1 line-clamp-2" 
          style="color: var(--text-secondary);"
        >
          {{ truncateSummary(post.summary) }}
        </p>
        <p class="text-[10px]" style="color: var(--text-muted);">
          {{ formatDate(post.publish_date) }}
        </p>
      </div>
    </div>
  </button>
</template>
