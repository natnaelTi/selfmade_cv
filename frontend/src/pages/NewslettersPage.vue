<script setup>
import { ref, onMounted, watch, inject } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import { getNewsletters, getPageIntros, getNewsletterCategories, addNewsletter } from '@/data/api'
import EditableNewsletterCard from '@/components/EditableNewsletterCard.vue'

const editMode = inject('editMode', ref(false))

const route = useRoute()
const router = useRouter()

const newsletters = ref([])
const categories = ref([])
const intro = ref('')
const loading = ref(true)
const selectedCategory = ref(route.query.category || '')
const addingNewsletter = ref(false)

async function handleAddNewsletter() {
  addingNewsletter.value = true
  try {
    const result = await addNewsletter({
      newsletter_name: 'New Newsletter',
      url: 'https://example.com'
    })
    if (result.status === 'success') {
      newsletters.value.unshift({
        name: result.name,
        newsletter_name: 'New Newsletter',
        url: 'https://example.com'
      })
    }
  } catch (e) {
    console.error('Failed to add newsletter:', e)
  } finally {
    addingNewsletter.value = false
  }
}

async function loadNewsletters() {
  loading.value = true
  try {
    const response = await getNewsletters(selectedCategory.value || null)
    if (response.status === 'success') {
      newsletters.value = response.data
    }
  } finally {
    loading.value = false
  }
}

function setCategory(category) {
  selectedCategory.value = category
  router.push({ query: category ? { category } : {} })
}

onMounted(async () => {
  try {
    const [introsRes, categoriesRes] = await Promise.all([
      getPageIntros(),
      getNewsletterCategories()
    ])
    
    if (introsRes.status === 'success') {
      intro.value = introsRes.data.newsletters || ''
    }
    
    if (categoriesRes.status === 'success') {
      categories.value = categoriesRes.data
    }
  } finally {
    await loadNewsletters()
  }
})

watch(selectedCategory, loadNewsletters)
</script>

<template>
  <div class="pt-12">
    <h1 class="text-2xl font-bold mb-4" style="font-family: var(--font-heading); color: var(--text-primary);">
      Newsletters
    </h1>
    <div v-if="intro" class="text-sm mb-10 leading-relaxed prose-content" style="color: var(--text-secondary);" v-html="intro"></div>
    
    <!-- Category Filter -->
    <div v-if="categories.length" class="flex flex-wrap gap-2 mb-6">
      <button
        @click="setCategory('')"
        class="px-3 py-1 rounded-full text-xs transition-colors"
        :style="{
          backgroundColor: !selectedCategory ? 'var(--text-primary)' : 'var(--bg-tertiary)',
          color: !selectedCategory ? 'var(--bg-primary)' : 'var(--text-secondary)'
        }"
      >
        All
      </button>
      <button
        v-for="cat in categories"
        :key="cat"
        @click="setCategory(cat)"
        class="px-3 py-1 rounded-full text-xs transition-colors"
        :style="{
          backgroundColor: selectedCategory === cat ? 'var(--text-primary)' : 'var(--bg-tertiary)',
          color: selectedCategory === cat ? 'var(--bg-primary)' : 'var(--text-secondary)'
        }"
      >
        {{ cat }}
      </button>
    </div>
    
    <!-- Add New Button -->
    <button
      v-if="editMode"
      @click="handleAddNewsletter"
      :disabled="addingNewsletter"
      class="w-full py-3 mb-6 rounded-lg border-2 border-dashed text-xs font-medium transition-colors hover:border-solid"
      style="border-color: var(--border-color); color: var(--text-muted);"
    >
      <svg class="w-4 h-4 inline-block mr-1" fill="none" stroke="currentColor" viewBox="0 0 24 24">
        <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 4v16m8-8H4" />
      </svg>
      {{ addingNewsletter ? 'Adding...' : 'Add New Newsletter' }}
    </button>
    
    <div v-if="loading" class="text-center py-10" style="color: var(--text-muted);">Loading...</div>
    
    <div v-else-if="newsletters.length" class="space-y-3">
      <!-- Editable cards in edit mode -->
      <EditableNewsletterCard
        v-if="editMode"
        v-for="newsletter in newsletters"
        :key="newsletter.name"
        :newsletter="newsletter"
        @updated="Object.assign(newsletters.find(n => n.name === newsletter.name) || {}, $event)"
        @deleted="newsletters.splice(newsletters.findIndex(n => n.name === newsletter.name), 1)"
      />
      
      <!-- Regular cards in view mode -->
      <a
        v-else
        v-for="newsletter in newsletters"
        :key="newsletter.name"
        :href="newsletter.url"
        target="_blank"
        class="block card p-3 hover:border-[var(--text-muted)] transition-colors group"
      >
        <div class="flex items-center gap-3">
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
            <div class="flex items-center gap-2 mb-0.5">
              <h3 class="text-sm font-medium" style="color: var(--text-primary);">{{ newsletter.newsletter_name }}</h3>
              <span 
                v-if="newsletter.category"
                class="text-[10px] px-1.5 py-0.5 rounded"
                style="background-color: var(--bg-tertiary); color: var(--text-muted);"
              >
                {{ newsletter.category }}
              </span>
            </div>
            <p class="text-xs" style="color: var(--text-secondary);">{{ newsletter.description }}</p>
          </div>
          <svg 
            class="w-4 h-4 flex-shrink-0 opacity-0 group-hover:opacity-100 transition-opacity" 
            fill="none" 
            stroke="currentColor" 
            viewBox="0 0 24 24"
            style="color: var(--text-muted);"
          >
            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M10 6H6a2 2 0 00-2 2v10a2 2 0 002 2h10a2 2 0 002-2v-4M14 4h6m0 0v6m0-6L10 14" />
          </svg>
        </div>
      </a>
    </div>
    
    <p v-else class="text-sm" style="color: var(--text-muted);">No newsletters yet.</p>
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
</style>
