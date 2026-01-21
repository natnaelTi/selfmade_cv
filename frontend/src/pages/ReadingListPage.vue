<script setup>
import { ref, onMounted, watch, inject } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import { getReadingList, getPageIntros, getReadingListCategories, addReadingListEntry } from '@/data/api'
import EditableReadingListCard from '@/components/EditableReadingListCard.vue'

const editMode = inject('editMode', ref(false))

const route = useRoute()
const router = useRouter()

const entries = ref([])
const categories = ref([])
const intro = ref('')
const loading = ref(true)
const selectedFilter = ref(route.query.filter || '')
const addingEntry = ref(false)

async function handleAddEntry() {
  addingEntry.value = true
  try {
    const result = await addReadingListEntry({
      title: 'New Reading Entry',
      url: 'https://example.com'
    })
    if (result.status === 'success') {
      entries.value.unshift({
        name: result.name,
        title: 'New Reading Entry',
        url: 'https://example.com'
      })
    }
  } catch (e) {
    console.error('Failed to add entry:', e)
  } finally {
    addingEntry.value = false
  }
}

async function loadEntries() {
  loading.value = true
  try {
    let response
    if (selectedFilter.value === 'recent') {
      response = await getReadingList(null, true)
    } else {
      response = await getReadingList(selectedFilter.value || null, false)
    }
    if (response.status === 'success') {
      entries.value = response.data
    }
  } finally {
    loading.value = false
  }
}

function setFilter(filter) {
  selectedFilter.value = filter
  router.push({ query: filter ? { filter } : {} })
}

onMounted(async () => {
  const [introsRes, categoriesRes] = await Promise.all([
    getPageIntros(),
    getReadingListCategories()
  ])
  
  if (introsRes.status === 'success') {
    intro.value = introsRes.data.reading || ''
  }
  
  if (categoriesRes.status === 'success') {
    categories.value = categoriesRes.data
  }
  
  await loadEntries()
})

watch(selectedFilter, loadEntries)
</script>

<template>
  <div class="pt-12">
    <h1 class="text-2xl font-bold mb-4" style="font-family: var(--font-heading); color: var(--text-primary);">
      My Reading List
    </h1>
    <div v-if="intro" class="text-sm mb-10 leading-relaxed prose-content" style="color: var(--text-secondary);" v-html="intro"></div>
    
    <div class="flex flex-wrap gap-2 mb-6">
      <button
        @click="setFilter('')"
        class="px-3 py-1 rounded-full text-xs transition-colors"
        :style="{
          backgroundColor: !selectedFilter ? 'var(--text-primary)' : 'var(--bg-tertiary)',
          color: !selectedFilter ? 'var(--bg-primary)' : 'var(--text-secondary)'
        }"
      >
        All
      </button>
      <button
        @click="setFilter('recent')"
        class="px-3 py-1 rounded-full text-xs transition-colors"
        :style="{
          backgroundColor: selectedFilter === 'recent' ? 'var(--text-primary)' : 'var(--bg-tertiary)',
          color: selectedFilter === 'recent' ? 'var(--bg-primary)' : 'var(--text-secondary)'
        }"
      >
        Recently Added
      </button>
      <button
        v-for="cat in categories"
        :key="cat"
        @click="setFilter(cat)"
        class="px-3 py-1 rounded-full text-xs transition-colors"
        :style="{
          backgroundColor: selectedFilter === cat ? 'var(--text-primary)' : 'var(--bg-tertiary)',
          color: selectedFilter === cat ? 'var(--bg-primary)' : 'var(--text-secondary)'
        }"
      >
        {{ cat }}
      </button>
    </div>
    
    <!-- Add New Button -->
    <button
      v-if="editMode"
      @click="handleAddEntry"
      :disabled="addingEntry"
      class="w-full py-3 mb-6 rounded-lg border-2 border-dashed text-xs font-medium transition-colors hover:border-solid"
      style="border-color: var(--border-color); color: var(--text-muted);"
    >
      <svg class="w-4 h-4 inline-block mr-1" fill="none" stroke="currentColor" viewBox="0 0 24 24">
        <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 4v16m8-8H4" />
      </svg>
      {{ addingEntry ? 'Adding...' : 'Add New Entry' }}
    </button>
    
    <div v-if="loading" class="text-center py-10" style="color: var(--text-muted);">Loading...</div>
    
    <div v-else-if="entries.length" class="space-y-3">
      <!-- Editable card in edit mode -->
      <EditableReadingListCard
        v-if="editMode"
        v-for="entry in entries"
        :key="entry.name"
        :entry="entry"
        @updated="Object.assign(entries.find(e => e.name === entry.name) || {}, $event)"
        @deleted="entries.splice(entries.findIndex(e => e.name === entry.name), 1)"
      />
      <!-- Regular display in view mode -->
      <template v-else>
        <component
          :is="entry.url ? 'a' : 'div'"
          v-for="entry in entries"
          :key="entry.name"
          :href="entry.url || undefined"
          :target="entry.url ? '_blank' : undefined"
          class="block card p-3 transition-colors"
          :class="entry.url ? 'hover:border-[var(--text-muted)] cursor-pointer' : ''"
        >
          <div class="flex items-start gap-3">
            <img 
              v-if="entry.image"
              :src="entry.image"
              :alt="entry.title"
              class="w-12 h-12 rounded-lg object-cover flex-shrink-0"
            />
            <div 
              v-else 
              class="w-12 h-12 rounded-lg flex items-center justify-center text-sm font-bold flex-shrink-0"
              style="background-color: var(--bg-tertiary); color: var(--text-muted);"
            >
              {{ entry.title?.charAt(0) }}
            </div>
            <div class="flex-1 min-w-0">
              <div class="flex items-center gap-2 mb-1">
                <h3 class="text-sm font-medium" style="color: var(--text-primary);">{{ entry.title }}</h3>
                <svg v-if="entry.url" class="w-3 h-3 flex-shrink-0" style="color: var(--text-muted);" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                  <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M10 6H6a2 2 0 00-2 2v10a2 2 0 002 2h10a2 2 0 002-2v-4M14 4h6m0 0v6m0-6L10 14" />
                </svg>
                <span 
                  v-if="entry.category"
                  class="text-[10px] px-2 py-0.5 rounded flex-shrink-0 ml-auto"
                  style="background-color: var(--bg-tertiary); color: var(--text-muted);"
                >
                  {{ entry.category }}
                </span>
              </div>
              <p v-if="entry.author" class="text-[10px] mb-1" style="color: var(--text-muted);">by {{ entry.author }}</p>
              <p v-if="entry.notes" class="text-xs mb-2 line-clamp-2" style="color: var(--text-secondary);">{{ entry.notes }}</p>
              <div v-if="entry.tags?.length" class="flex flex-wrap gap-1">
                <span
                  v-for="tag in entry.tags"
                  :key="tag"
                  class="text-[10px] px-1.5 py-0.5 rounded"
                  style="background-color: var(--bg-secondary); color: var(--text-muted);"
                >
                  {{ tag }}
                </span>
              </div>
            </div>
          </div>
        </component>
      </template>
    </div>
    
    <p v-else class="text-sm" style="color: var(--text-muted);">No entries yet.</p>
  </div>
</template>

<style scoped>
.prose-content :deep(p) {
  margin-bottom: 0.75rem;
}
.prose-content :deep(p:last-child) {
  margin-bottom: 0;
}
.prose-content :deep(a) {
  color: var(--text-primary);
  text-decoration: underline;
}
.line-clamp-2 {
  display: -webkit-box;
  -webkit-line-clamp: 2;
  -webkit-box-orient: vertical;
  overflow: hidden;
}
</style>
