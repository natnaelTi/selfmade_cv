<script setup>
import { ref, onMounted, watch } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import { getTalent, getPageIntros, getHome, getTalentRoles } from '@/data/api'

const route = useRoute()
const router = useRouter()

const entries = ref([])
const roles = ref([])
const intro = ref('')
const email = ref('')
const loading = ref(true)
const selectedRole = ref(route.query.role || '')

async function loadEntries() {
  loading.value = true
  try {
    const response = await getTalent(selectedRole.value || null)
    if (response.status === 'success') {
      entries.value = response.data
    }
  } finally {
    loading.value = false
  }
}

function setRole(role) {
  selectedRole.value = role
  router.push({ query: role ? { role } : {} })
}

onMounted(async () => {
  const [introsRes, homeRes, rolesRes] = await Promise.all([
    getPageIntros(),
    getHome(),
    getTalentRoles()
  ])
  if (introsRes.status === 'success') {
    intro.value = introsRes.data.talent || ''
  }
  if (homeRes.status === 'success') {
    email.value = homeRes.data.email || ''
  }
  if (rolesRes.status === 'success') {
    roles.value = rolesRes.data
  }
  await loadEntries()
})

watch(selectedRole, loadEntries)
</script>

<template>
  <div class="pt-12">
    <h1 class="text-2xl font-bold mb-4" style="font-family: var(--font-heading); color: var(--text-primary);">
      Talent
    </h1>
    <div v-if="intro" class="text-sm mb-10 leading-relaxed prose-content" style="color: var(--text-secondary);" v-html="intro"></div>
    
    <!-- CTA Card for Collaboration -->
    <div 
      class="card p-4 mb-8 flex items-center justify-between gap-4"
      style="background: linear-gradient(135deg, var(--bg-tertiary) 0%, var(--bg-secondary) 100%);"
    >
      <div class="flex-1">
        <h3 class="text-sm font-semibold mb-1" style="color: var(--text-primary);">
          Looking for new opportunities?
        </h3>
        <p class="text-xs" style="color: var(--text-secondary);">
          If you're talented and seeking exciting collaborations, I'd love to hear from you. Let's create something amazing together.
        </p>
      </div>
      <a 
        :href="`mailto:${email}?subject=I'm Looking for New Opportunities`"
        class="flex-shrink-0 px-4 py-2 rounded-lg text-xs font-medium transition-opacity hover:opacity-90"
        style="background-color: var(--text-primary); color: var(--bg-primary);"
      >
        I'm Looking
      </a>
    </div>
    
    <div v-if="roles.length" class="flex flex-wrap gap-2 mb-6">
      <button
        @click="setRole('')"
        class="px-3 py-1 rounded-full text-xs transition-colors"
        :style="{
          backgroundColor: !selectedRole ? 'var(--text-primary)' : 'var(--bg-tertiary)',
          color: !selectedRole ? 'var(--bg-primary)' : 'var(--text-secondary)'
        }"
      >
        All
      </button>
      <button
        v-for="r in roles"
        :key="r"
        @click="setRole(r)"
        class="px-3 py-1 rounded-full text-xs transition-colors"
        :style="{
          backgroundColor: selectedRole === r ? 'var(--text-primary)' : 'var(--bg-tertiary)',
          color: selectedRole === r ? 'var(--bg-primary)' : 'var(--text-secondary)'
        }"
      >
        {{ r }}
      </button>
    </div>
    
    <div v-if="loading" class="text-center py-10" style="color: var(--text-muted);">Loading...</div>
    
    <div v-else-if="entries.length" class="space-y-3">
      <component
        :is="entry.website ? 'a' : 'div'"
        v-for="entry in entries"
        :key="entry.name"
        :href="entry.website || undefined"
        :target="entry.website ? '_blank' : undefined"
        class="block card p-3 transition-colors group"
        :class="entry.website ? 'hover:border-[var(--text-muted)] cursor-pointer' : ''"
      >
        <div class="flex items-start gap-3">
          <!-- Image/Logo -->
          <img 
            v-if="entry.image"
            :src="entry.image"
            :alt="entry.talent_name"
            class="w-12 h-12 rounded-lg object-cover flex-shrink-0"
          />
          <div 
            v-else 
            class="w-12 h-12 rounded-lg flex items-center justify-center text-sm font-bold flex-shrink-0"
            style="background-color: var(--bg-tertiary); color: var(--text-muted);"
          >
            {{ entry.talent_name?.charAt(0) }}
          </div>
          
          <div class="flex-1 min-w-0">
            <div class="flex items-center gap-2 mb-1">
              <h3 class="text-sm font-medium" style="color: var(--text-primary);">{{ entry.talent_name }}</h3>
              <!-- External link icon -->
              <svg 
                v-if="entry.website" 
                class="w-3 h-3 flex-shrink-0 opacity-0 group-hover:opacity-100 transition-opacity" 
                fill="none" 
                stroke="currentColor" 
                viewBox="0 0 24 24"
                style="color: var(--text-muted);"
              >
                <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M10 6H6a2 2 0 00-2 2v10a2 2 0 002 2h10a2 2 0 002-2v-4M14 4h6m0 0v6m0-6L10 14" />
              </svg>
            </div>
            <p v-if="entry.notable_work" class="text-xs mb-2" style="color: var(--text-secondary);">{{ entry.notable_work }}</p>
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
          
          <span 
            class="text-[10px] px-2 py-0.5 rounded flex-shrink-0"
            style="background-color: var(--bg-tertiary); color: var(--text-muted);"
          >
            {{ entry.role }}
          </span>
        </div>
      </component>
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
</style>
