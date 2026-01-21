<script setup>
import { ref, onMounted, computed, inject } from 'vue'
import { getHome, saveSiteSettings } from '@/data/api'
import { initGreeting, getGreeting } from '@/utils/greetings'
import { isDarkMode } from '@/utils/theme'
import UpdateCard from '@/components/UpdateCard.vue'
import EditableUpdateCard from '@/components/EditableUpdateCard.vue'
import LinkIcon from '@/components/LinkIcon.vue'
import EditableText from '@/components/EditableText.vue'

const editMode = inject('editMode', ref(false))

const data = ref(null)
const loading = ref(true)
const error = ref(null)
const greeting = ref('Hello')

async function saveField(field, value) {
  try {
    await saveSiteSettings(field, value)
  } catch (e) {
    console.error('Failed to save:', e)
  }
}

const profilePicture = computed(() => {
  if (!data.value) return null
  if (isDarkMode.value && data.value.profile_picture_dark) {
    return data.value.profile_picture_dark
  }
  return data.value.profile_picture
})

const groupedSections = computed(() => {
  if (!data.value?.homepage_sections) return {}
  
  const grouped = { 1: { 1: null, 2: null }, 2: { 1: null, 2: null }, 3: { 1: null, 2: null } }
  
  for (const section of data.value.homepage_sections) {
    const col = parseInt(section.column)
    const row = parseInt(section.row)
    if (grouped[col] && grouped[col][row] !== undefined) {
      grouped[col][row] = section
    }
  }
  
  return grouped
})

onMounted(async () => {
  try {
    const [response] = await Promise.all([
      getHome(),
      initGreeting().then(g => { greeting.value = g })
    ])
    if (response.status === 'success') {
      data.value = response.data
    }
  } catch (e) {
    error.value = e.message
  } finally {
    loading.value = false
  }
})
</script>

<template>
  <div>
    <div v-if="loading" class="text-center py-20" style="color: var(--text-muted)">Loading...</div>
    <div v-else-if="error" class="text-red-500">{{ error }}</div>
    <div v-else-if="data">
      <!-- Hero Section -->
      <header class="text-center mb-12">
        <!-- Profile Picture -->
        <div class="mb-6">
          <img 
            v-if="profilePicture"
            :src="profilePicture"
            alt="Profile"
            class="mx-auto object-cover w-32 h-32 sm:w-40 sm:h-40 md:w-48 md:h-48 lg:w-56 lg:h-56"
          />
          <div 
            v-else
            class="mx-auto flex items-center justify-center text-4xl w-32 h-32 sm:w-40 sm:h-40 md:w-48 md:h-48 lg:w-56 lg:h-56"
            style="background-color: var(--bg-tertiary); color: var(--text-muted);"
          >
            👤
          </div>
        </div>
        
        <!-- Dynamic Greeting -->
        <h1 
          class="text-3xl sm:text-4xl md:text-5xl lg:text-6xl font-bold mb-3"
          style="font-family: var(--font-heading); color: var(--text-primary);"
        >
          {{ greeting }}
        </h1>
        
        <!-- Name -->
        <p class="text-lg font-medium mb-2" style="color: var(--text-primary);">
          I am <EditableText 
            v-model="data.owner_name" 
            @save="saveField('owner_name', $event)"
            placeholder="Your Name"
          />
        </p>
        
        <!-- Slogan -->
        <p class="text-base" style="color: var(--text-secondary);">
          <EditableText 
            v-model="data.slogan" 
            @save="saveField('slogan', $event)"
            placeholder="Your tagline or slogan"
          />
        </p>
      </header>
      
      <!-- Navigation Tips Section -->
      <section v-if="data.homepage_tip" class="mb-12">
        <p class="text-sm mb-4" style="color: var(--text-muted);">
          {{ data.homepage_tip }}
        </p>
        
        <div class="grid grid-cols-1 md:grid-cols-3 gap-4 md:gap-0">
          <!-- Column 1 -->
          <div class="pr-4" style="border-left: 1px solid rgba(var(--border-color-rgb, 128, 128, 128), 0.5);">
            <div v-if="groupedSections[1]?.[1]" class="py-3 pl-4">
              <p class="text-xs leading-relaxed" style="color: var(--text-secondary);">
                {{ groupedSections[1][1].content_text }}
                <router-link 
                  v-if="groupedSections[1][1].link_url && !groupedSections[1][1].is_external_link"
                  :to="groupedSections[1][1].link_url"
                  class="font-medium underline"
                  style="color: var(--text-primary);"
                >
                  {{ groupedSections[1][1].link_text }}
                  <LinkIcon :external="false" />
                </router-link>
                <a 
                  v-else-if="groupedSections[1][1].link_url"
                  :href="groupedSections[1][1].link_url"
                  target="_blank"
                  class="font-medium underline"
                  style="color: var(--text-primary);"
                >
                  {{ groupedSections[1][1].link_text }}
                  <LinkIcon :external="true" />
                </a>
              </p>
            </div>
            <div v-if="groupedSections[1]?.[2]" class="py-3 pl-4 border-t" style="border-color: var(--border-color);">
              <p class="text-xs leading-relaxed" style="color: var(--text-secondary);">
                {{ groupedSections[1][2].content_text }}
                <router-link 
                  v-if="groupedSections[1][2].link_url && !groupedSections[1][2].is_external_link"
                  :to="groupedSections[1][2].link_url"
                  class="font-medium underline"
                  style="color: var(--text-primary);"
                >
                  {{ groupedSections[1][2].link_text }}
                  <LinkIcon :external="false" />
                </router-link>
                <a 
                  v-else-if="groupedSections[1][2].link_url"
                  :href="groupedSections[1][2].link_url"
                  target="_blank"
                  class="font-medium underline"
                  style="color: var(--text-primary);"
                >
                  {{ groupedSections[1][2].link_text }}
                  <LinkIcon :external="true" />
                </a>
              </p>
            </div>
          </div>
          
          <!-- Column 2 -->
          <div class="pr-4" style="border-left: 1px solid rgba(var(--border-color-rgb, 128, 128, 128), 0.5);">
            <div v-if="groupedSections[2]?.[1]" class="py-3 pl-4">
              <p class="text-xs leading-relaxed" style="color: var(--text-secondary);">
                {{ groupedSections[2][1].content_text }}
                <router-link 
                  v-if="groupedSections[2][1].link_url && !groupedSections[2][1].is_external_link"
                  :to="groupedSections[2][1].link_url"
                  class="font-medium underline"
                  style="color: var(--text-primary);"
                >
                  {{ groupedSections[2][1].link_text }}
                  <LinkIcon :external="false" />
                </router-link>
                <a 
                  v-else-if="groupedSections[2][1].link_url"
                  :href="groupedSections[2][1].link_url"
                  target="_blank"
                  class="font-medium underline"
                  style="color: var(--text-primary);"
                >
                  {{ groupedSections[2][1].link_text }}
                  <LinkIcon :external="true" />
                </a>
              </p>
            </div>
            <div v-if="groupedSections[2]?.[2]" class="py-3 pl-4 border-t" style="border-color: var(--border-color);">
              <p class="text-xs leading-relaxed" style="color: var(--text-secondary);">
                {{ groupedSections[2][2].content_text }}
                <router-link 
                  v-if="groupedSections[2][2].link_url && !groupedSections[2][2].is_external_link"
                  :to="groupedSections[2][2].link_url"
                  class="font-medium underline"
                  style="color: var(--text-primary);"
                >
                  {{ groupedSections[2][2].link_text }}
                  <LinkIcon :external="false" />
                </router-link>
                <a 
                  v-else-if="groupedSections[2][2].link_url"
                  :href="groupedSections[2][2].link_url"
                  target="_blank"
                  class="font-medium underline"
                  style="color: var(--text-primary);"
                >
                  {{ groupedSections[2][2].link_text }}
                  <LinkIcon :external="true" />
                </a>
              </p>
            </div>
          </div>
          
          <!-- Column 3 -->
          <div style="border-left: 1px solid rgba(var(--border-color-rgb, 128, 128, 128), 0.5);">
            <div v-if="groupedSections[3]?.[1]" class="py-3 pl-4">
              <p class="text-xs leading-relaxed" style="color: var(--text-secondary);">
                {{ groupedSections[3][1].content_text }}
                <router-link 
                  v-if="groupedSections[3][1].link_url && !groupedSections[3][1].is_external_link"
                  :to="groupedSections[3][1].link_url"
                  class="font-medium underline"
                  style="color: var(--text-primary);"
                >
                  {{ groupedSections[3][1].link_text }}
                  <LinkIcon :external="false" />
                </router-link>
                <a 
                  v-else-if="groupedSections[3][1].link_url"
                  :href="groupedSections[3][1].link_url"
                  target="_blank"
                  class="font-medium underline"
                  style="color: var(--text-primary);"
                >
                  {{ groupedSections[3][1].link_text }}
                  <LinkIcon :external="true" />
                </a>
              </p>
            </div>
            <div v-if="groupedSections[3]?.[2]" class="py-3 pl-4 border-t" style="border-color: var(--border-color);">
              <p class="text-xs leading-relaxed" style="color: var(--text-secondary);">
                {{ groupedSections[3][2].content_text }}
                <router-link 
                  v-if="groupedSections[3][2].link_url && !groupedSections[3][2].is_external_link"
                  :to="groupedSections[3][2].link_url"
                  class="font-medium underline"
                  style="color: var(--text-primary);"
                >
                  {{ groupedSections[3][2].link_text }}
                  <LinkIcon :external="false" />
                </router-link>
                <a 
                  v-else-if="groupedSections[3][2].link_url"
                  :href="groupedSections[3][2].link_url"
                  target="_blank"
                  class="font-medium underline"
                  style="color: var(--text-primary);"
                >
                  {{ groupedSections[3][2].link_text }}
                  <LinkIcon :external="true" />
                </a>
              </p>
            </div>
          </div>
        </div>
      </section>
      
      <!-- Recent Updates Section -->
      <section v-if="data.updates && data.updates.length">
        <div class="flex items-center justify-between mb-4">
          <h2 class="text-base font-semibold" style="font-family: var(--font-heading); color: var(--text-primary);">
            Recent Updates
          </h2>
          <router-link 
            to="/about?tab=updates"
            class="text-xs font-medium px-3 py-1.5 rounded-lg transition-colors"
            style="background-color: var(--bg-tertiary); color: var(--text-secondary);"
          >
            View All
            <LinkIcon :external="false" />
          </router-link>
        </div>
        
        <div class="space-y-3">
          <!-- Use editable cards when in edit mode -->
          <template v-if="editMode">
            <EditableUpdateCard
              v-for="(update, index) in data.updates"
              :key="index"
              :index="index"
              :title="update.title"
              :content="update.content"
              :date="update.date"
              :icon="update.icon"
              :url="update.url"
              :isExternal="update.is_external"
              @updated="Object.assign(data.updates[index], $event)"
              @deleted="data.updates.splice(index, 1)"
            />
          </template>
          <!-- Regular cards for view mode -->
          <template v-else>
            <UpdateCard
              v-for="(update, index) in data.updates"
              :key="index"
              :title="update.title"
              :content="update.content"
              :date="update.date"
              :icon="update.icon"
              :url="update.url"
              :isExternal="update.is_external"
            />
          </template>
        </div>
      </section>
    </div>
  </div>
</template>
