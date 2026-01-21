<script setup>
import { ref, onMounted, watch } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import { getAestheticGoods, getPageIntros, getAestheticGoodCategories } from '@/data/api'

const route = useRoute()
const router = useRouter()

const goods = ref([])
const categories = ref([])
const intro = ref('')
const loading = ref(true)
const selectedCategory = ref(route.query.category || '')

async function loadGoods() {
  loading.value = true
  try {
    const response = await getAestheticGoods(selectedCategory.value || null)
    if (response.status === 'success') {
      goods.value = response.data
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
  const [introsRes, categoriesRes] = await Promise.all([
    getPageIntros(),
    getAestheticGoodCategories()
  ])
  
  if (introsRes.status === 'success') {
    intro.value = introsRes.data.aesthetic_goods || ''
  }
  
  if (categoriesRes.status === 'success') {
    categories.value = categoriesRes.data
  }
  
  await loadGoods()
})

watch(selectedCategory, loadGoods)
</script>

<template>
  <div class="pt-12">
    <h1 class="text-2xl font-bold mb-4" style="font-family: var(--font-heading); color: var(--text-primary);">
      Stuff I Like
    </h1>
    <div v-if="intro" class="text-sm mb-10 leading-relaxed prose-content" style="color: var(--text-secondary);" v-html="intro"></div>
    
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
    
    <div v-if="loading" class="text-center py-10" style="color: var(--text-muted);">Loading...</div>
    
    <div v-else-if="goods.length" class="grid grid-cols-1 sm:grid-cols-2 gap-4">
      <div
        v-for="good in goods"
        :key="good.name"
        class="card overflow-hidden"
      >
        <!-- Full-width image -->
        <div 
          v-if="good.image" 
          class="w-full aspect-[4/3] overflow-hidden"
          style="background-color: var(--bg-tertiary);"
        >
          <img 
            :src="good.image"
            :alt="good.title"
            class="w-full h-full object-cover"
          />
        </div>
        <div 
          v-else 
          class="w-full aspect-[4/3] flex items-center justify-center"
          style="background-color: var(--bg-tertiary);"
        >
          <span class="text-3xl font-bold" style="color: var(--text-muted);">
            {{ good.title?.charAt(0) }}
          </span>
        </div>
        
        <div class="p-4">
          <div class="flex items-start justify-between gap-2 mb-1">
            <h3 class="text-sm font-medium" style="color: var(--text-primary);">{{ good.title }}</h3>
            <span 
              v-if="good.category"
              class="text-[10px] px-1.5 py-0.5 rounded flex-shrink-0"
              style="background-color: var(--bg-tertiary); color: var(--text-muted);"
            >
              {{ good.category }}
            </span>
          </div>
          <p v-if="good.brand" class="text-[10px] mb-1" style="color: var(--text-muted);">{{ good.brand }}</p>
          <p v-if="good.description" class="text-xs leading-relaxed" style="color: var(--text-secondary);">{{ good.description }}</p>
        </div>
      </div>
    </div>
    
    <p v-else class="text-sm" style="color: var(--text-muted);">No items yet.</p>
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
