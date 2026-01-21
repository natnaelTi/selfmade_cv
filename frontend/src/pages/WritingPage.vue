<script setup>
import { ref, onMounted, watch, inject } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import { getPosts, getPageIntros, getBlogCategories, addBlogPost } from '@/data/api'
import EditableBlogPostCard from '@/components/EditableBlogPostCard.vue'

const editMode = inject('editMode', ref(false))

const route = useRoute()
const router = useRouter()

const posts = ref([])
const categories = ref([])
const intro = ref('')
const loading = ref(true)
const selectedCategory = ref(route.query.category || '')
const addingPost = ref(false)

async function handleAddPost() {
  addingPost.value = true
  try {
    const slug = 'new-post-' + Date.now()
    const result = await addBlogPost({
      title: 'New Post',
      slug: slug,
      publish_date: new Date().toISOString().split('T')[0]
    })
    if (result.status === 'success') {
      posts.value.unshift({
        name: result.name,
        title: 'New Post',
        slug: slug,
        publish_date: new Date().toISOString().split('T')[0]
      })
    }
  } catch (e) {
    console.error('Failed to add post:', e)
  } finally {
    addingPost.value = false
  }
}

async function loadPosts() {
  loading.value = true
  try {
    const response = await getPosts(selectedCategory.value || null)
    if (response.status === 'success') {
      posts.value = response.data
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
      getBlogCategories()
    ])
    
    if (introsRes.status === 'success') {
      intro.value = introsRes.data.writing || ''
    }
    
    if (categoriesRes.status === 'success') {
      categories.value = categoriesRes.data
    }
  } finally {
    await loadPosts()
  }
})

watch(selectedCategory, loadPosts)

function formatDate(dateStr) {
  if (!dateStr) return ''
  return new Date(dateStr).toLocaleDateString('en-US', {
    year: 'numeric',
    month: 'long',
    day: 'numeric'
  })
}
</script>

<template>
  <div class="pt-12">
    <h1 class="text-2xl font-bold mb-4" style="font-family: var(--font-heading); color: var(--text-primary);">
      Writing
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
      @click="handleAddPost"
      :disabled="addingPost"
      class="w-full py-3 mb-6 rounded-lg border-2 border-dashed text-xs font-medium transition-colors hover:border-solid"
      style="border-color: var(--border-color); color: var(--text-muted);"
    >
      <svg class="w-4 h-4 inline-block mr-1" fill="none" stroke="currentColor" viewBox="0 0 24 24">
        <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 4v16m8-8H4" />
      </svg>
      {{ addingPost ? 'Adding...' : 'Add New Post' }}
    </button>
    
    <div v-if="loading" class="text-center py-10" style="color: var(--text-muted);">Loading...</div>
    
    <div v-else-if="posts.length" class="space-y-4">
      <template v-for="post in posts" :key="post.slug">
        <EditableBlogPostCard
          v-if="editMode"
          :post="post"
          @updated="Object.assign(posts.find(p => p.name === post.name) || {}, $event)"
          @deleted="posts.splice(posts.findIndex(p => p.name === post.name), 1)"
        />
        <router-link
          v-else
          :to="`/writing/${post.slug}`"
          class="block card p-4 hover:border-[var(--text-muted)] transition-colors"
        >
          <div class="flex items-start gap-3">
            <img 
              v-if="post.thumbnail"
              :src="post.thumbnail"
              :alt="post.title"
              class="w-16 h-16 rounded-lg object-cover flex-shrink-0"
            />
            <div 
              v-else 
              class="w-16 h-16 rounded-lg flex items-center justify-center text-lg font-bold flex-shrink-0"
              style="background-color: var(--bg-tertiary); color: var(--text-muted);"
            >
              {{ post.title?.charAt(0) }}
            </div>
            <div class="flex-1 min-w-0">
              <div class="flex items-start justify-between gap-2 mb-1">
                <h2 class="text-sm font-semibold" style="color: var(--text-primary);">
                  {{ post.title }}
                </h2>
                <span 
                  v-if="post.category" 
                  class="text-[10px] px-2 py-0.5 rounded flex-shrink-0"
                  style="background-color: var(--bg-tertiary); color: var(--text-muted);"
                >
                  {{ post.category }}
                </span>
              </div>
              <p class="text-xs leading-relaxed mb-2 line-clamp-2" style="color: var(--text-secondary);">
                {{ post.summary }}
              </p>
              <p class="text-[10px]" style="color: var(--text-muted);">
                {{ formatDate(post.publish_date) }}
              </p>
            </div>
          </div>
        </router-link>
      </template>
    </div>
    
    <p v-else class="text-sm" style="color: var(--text-muted);">No posts yet.</p>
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
