<script setup>
import { ref, onMounted, computed, inject } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import { getProjects, getPageIntros, addProject } from '@/data/api'
import EditableProjectCard from '@/components/EditableProjectCard.vue'

const editMode = inject('editMode', ref(false))

const route = useRoute()
const router = useRouter()

const allProjects = ref([])
const intro = ref('')
const loading = ref(true)
const selectedCategory = ref(route.query.category || '')
const addingProject = ref(false)

async function handleAddProject() {
  addingProject.value = true
  try {
    const slug = 'new-project-' + Date.now()
    const result = await addProject({
      title: 'New Project',
      slug: slug,
      date: new Date().toISOString().split('T')[0]
    })
    if (result.status === 'success') {
      allProjects.value.unshift({
        name: result.name,
        title: 'New Project',
        slug: slug,
        date: new Date().toISOString().split('T')[0]
      })
    }
  } catch (e) {
    console.error('Failed to add project:', e)
  } finally {
    addingProject.value = false
  }
}

const categories = computed(() => {
  const cats = new Set()
  allProjects.value.forEach(p => {
    if (p.category) cats.add(p.category)
  })
  return Array.from(cats).sort()
})

const filteredProjects = computed(() => {
  let filtered = allProjects.value
  if (selectedCategory.value) {
    filtered = filtered.filter(p => p.category === selectedCategory.value)
  }
  return filtered.sort((a, b) => new Date(b.date) - new Date(a.date))
})

function setCategory(category) {
  selectedCategory.value = category
  router.push({ query: category ? { category } : {} })
}

onMounted(async () => {
  try {
    const [projectsRes, introsRes] = await Promise.all([
      getProjects(),
      getPageIntros()
    ])
    
    if (projectsRes.status === 'success') {
      allProjects.value = projectsRes.data
    }
    
    if (introsRes.status === 'success') {
      intro.value = introsRes.data.projects || ''
    }
  } finally {
    loading.value = false
  }
})

function formatDate(dateStr) {
  if (!dateStr) return ''
  const date = new Date(dateStr)
  return date.toLocaleDateString('en-US', {
    month: 'short',
    year: 'numeric'
  })
}

function stripHtml(html) {
  if (!html) return ''
  const tmp = document.createElement('div')
  tmp.innerHTML = html
  return tmp.textContent || tmp.innerText || ''
}
</script>

<template>
  <div class="pt-12">
    <h1 class="text-2xl font-bold mb-4" style="font-family: var(--font-heading); color: var(--text-primary);">
      Projects
    </h1>
    <div v-if="intro" class="text-sm mb-10 leading-relaxed prose-content" style="color: var(--text-secondary);" v-html="intro"></div>
    
    <!-- Category Filter -->
    <div v-if="categories.length" class="flex flex-wrap gap-2 mb-8">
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
      @click="handleAddProject"
      :disabled="addingProject"
      class="w-full py-3 mb-6 rounded-lg border-2 border-dashed text-xs font-medium transition-colors hover:border-solid"
      style="border-color: var(--border-color); color: var(--text-muted);"
    >
      <svg class="w-4 h-4 inline-block mr-1" fill="none" stroke="currentColor" viewBox="0 0 24 24">
        <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 4v16m8-8H4" />
      </svg>
      {{ addingProject ? 'Adding...' : 'Add New Project' }}
    </button>
    
    <div v-if="loading" class="text-center py-10" style="color: var(--text-muted);">Loading...</div>
    
    <div v-else-if="filteredProjects.length" class="relative">
      <!-- Timeline container -->
      <div class="relative">
        <!-- Timeline projects -->
        <div 
          v-for="(project, index) in filteredProjects" 
          :key="project.slug"
          class="relative flex gap-3 sm:gap-6 pb-8 last:pb-0"
        >
          <!-- Date column (left side) - hidden on mobile -->
          <div class="hidden sm:block w-20 flex-shrink-0 text-right pt-1">
            <span class="text-xs font-medium" style="color: var(--text-muted);">
              {{ formatDate(project.date) }}
            </span>
          </div>
          
          <!-- Timeline line and node -->
          <div class="relative flex flex-col items-center">
            <!-- Node -->
            <div 
              class="w-3 h-3 rounded-full flex-shrink-0 z-10"
              style="background-color: var(--text-primary); border: 2px solid var(--bg-primary);"
            ></div>
            <!-- Vertical line (not on last item) -->
            <div 
              v-if="index < filteredProjects.length - 1"
              class="w-0.5 flex-grow mt-1"
              style="background-color: var(--border-color);"
            ></div>
          </div>
          
          <!-- Project card -->
          <div class="flex-1 -mt-1">
            <!-- Editable in edit mode -->
            <EditableProjectCard
              v-if="editMode"
              :project="project"
              @updated="Object.assign(allProjects.find(p => p.name === project.name) || {}, $event)"
              @deleted="allProjects.splice(allProjects.findIndex(p => p.name === project.name), 1)"
            />
            <!-- Regular card in view mode -->
            <router-link
              v-else
              :to="`/projects/${project.slug}`"
              class="block card overflow-hidden hover:border-[var(--text-muted)] transition-colors"
            >
              <!-- Thumbnail -->
              <div v-if="project.cover_image" class="relative h-40 overflow-hidden">
                <img 
                  :src="project.cover_image"
                  :alt="project.title"
                  class="w-full h-full object-cover"
                />
                <div class="absolute inset-0 bg-gradient-to-t from-black/30 to-transparent"></div>
              </div>
              
              <!-- Content -->
              <div class="p-3 sm:p-4">
                <!-- Mobile date -->
                <p class="text-[10px] mb-1 sm:hidden" style="color: var(--text-muted);">
                  {{ formatDate(project.date) }}
                </p>
                <div class="flex items-start justify-between gap-2 mb-2">
                  <h3 class="text-sm font-semibold" style="color: var(--text-primary);">
                    {{ project.title }}
                  </h3>
                  <span 
                    v-if="project.category" 
                    class="text-[10px] px-2 py-0.5 rounded flex-shrink-0"
                    style="background-color: var(--bg-tertiary); color: var(--text-muted);"
                  >
                    {{ project.category }}
                  </span>
                </div>
                
                <p 
                  v-if="project.description" 
                  class="text-xs leading-relaxed mb-3 line-clamp-2"
                  style="color: var(--text-secondary);"
                >
                  {{ stripHtml(project.description) }}
                </p>
                
                <!-- Tags -->
                <div v-if="project.tags?.length" class="flex flex-wrap gap-1">
                  <span 
                    v-for="tag in project.tags" 
                    :key="tag"
                    class="text-[10px] px-1.5 py-0.5 rounded"
                    style="background-color: var(--bg-secondary); color: var(--text-muted);"
                  >
                    {{ tag }}
                  </span>
                </div>
              </div>
            </router-link>
          </div>
        </div>
      </div>
    </div>
    
    <p v-else class="text-sm" style="color: var(--text-muted);">No projects yet.</p>
  </div>
</template>

<style scoped>
.line-clamp-2 {
  display: -webkit-box;
  -webkit-line-clamp: 2;
  -webkit-box-orient: vertical;
  overflow: hidden;
}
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
