<script setup>
import { ref, onMounted, watch, computed } from 'vue'
import { useRoute } from 'vue-router'
import { getPost } from '@/data/api'

const route = useRoute()
const post = ref(null)
const loading = ref(true)
const error = ref(null)

async function loadPost() {
  loading.value = true
  error.value = null
  
  try {
    const response = await getPost(route.params.slug)
    if (response.status === 'success') {
      post.value = response.data
    } else {
      error.value = response.message
    }
  } catch (e) {
    error.value = e.message
  } finally {
    loading.value = false
  }
}

onMounted(loadPost)
watch(() => route.params.slug, loadPost)

function formatDate(dateStr) {
  if (!dateStr) return ''
  return new Date(dateStr).toLocaleDateString('en-US', {
    year: 'numeric',
    month: 'long',
    day: 'numeric'
  })
}

const renderedContent = computed(() => {
  if (!post.value?.content) return ''
  return post.value.content
    .replace(/^### (.*$)/gim, '<h3>$1</h3>')
    .replace(/^## (.*$)/gim, '<h2>$1</h2>')
    .replace(/^# (.*$)/gim, '<h1>$1</h1>')
    .replace(/\*\*(.*)\*\*/gim, '<strong>$1</strong>')
    .replace(/\*(.*)\*/gim, '<em>$1</em>')
    .replace(/^\- (.*$)/gim, '<li>$1</li>')
    .replace(/^\d+\. (.*$)/gim, '<li>$1</li>')
    .replace(/\n\n/g, '</p><p>')
    .replace(/^(?!<[hlopul])/gim, '<p>')
})
</script>

<template>
  <div>
    <router-link to="/writing" class="text-ink-gray-5 hover:text-ink-gray-7 dark:hover:text-ink-gray-3 mb-4 inline-block">
      ← Back to Writing
    </router-link>
    
    <div v-if="loading" class="text-ink-gray-5">Loading...</div>
    <div v-else-if="error" class="text-red-500">{{ error }}</div>
    <article v-else-if="post">
      <header class="mb-8">
        <h1 class="text-3xl font-bold text-ink-gray-9 dark:text-ink-white mb-2">
          {{ post.title }}
        </h1>
        <p class="text-ink-gray-5">{{ formatDate(post.publish_date) }}</p>
      </header>
      
      <div class="prose max-w-none" v-html="renderedContent"></div>
    </article>
  </div>
</template>
