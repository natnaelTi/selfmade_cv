<script setup>
import { ref, onMounted, watch, inject } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import { getAbout, getAllUpdates, getCareer, getEducation, saveSiteSettings, addUpdate, addCareer, addEducation } from '@/data/api'
import UpdateCard from '@/components/UpdateCard.vue'
import EditableUpdateCard from '@/components/EditableUpdateCard.vue'
import EditableCareerCard from '@/components/EditableCareerCard.vue'
import EditableEducationCard from '@/components/EditableEducationCard.vue'
import CareerPopup from '@/components/CareerPopup.vue'
import EducationPopup from '@/components/EducationPopup.vue'
import SocialIcon from '@/components/SocialIcon.vue'
import EditableText from '@/components/EditableText.vue'
import RichTextEditor from '@/components/RichTextEditor.vue'

const editMode = inject('editMode', ref(false))

const route = useRoute()
const router = useRouter()

async function saveField(field, value) {
  try {
    await saveSiteSettings(field, value)
  } catch (e) {
    console.error('Failed to save:', e)
  }
}

const data = ref(null)
const updates = ref([])
const careers = ref([])
const education = ref([])
const loading = ref(true)
const activeTab = ref(route.query.tab || 'updates')
const selectedCareer = ref(null)
const selectedEducation = ref(null)
const copied = ref(false)

const tabs = [
  { id: 'updates', label: 'Recent Updates', icon: 'bell' },
  { id: 'career', label: 'Career', icon: 'briefcase' },
  { id: 'education', label: 'Education', icon: 'academic' },
  { id: 'linkedin', label: 'LinkedIn', icon: 'linkedin' },
  { id: 'instagram', label: 'Instagram', icon: 'instagram' },
]

watch(() => route.query.tab, (newTab) => {
  if (newTab) activeTab.value = newTab
})

function setTab(tabId) {
  activeTab.value = tabId
  router.replace({ query: { tab: tabId } })
}

function copyEmail() {
  navigator.clipboard.writeText(data.value?.email || '')
  copied.value = true
  setTimeout(() => copied.value = false, 2000)
}

const addingUpdate = ref(false)
const addingCareer = ref(false)
const addingEducation = ref(false)

async function handleAddUpdate() {
  addingUpdate.value = true
  try {
    const result = await addUpdate({
      title: 'New Update',
      content: '',
      date: new Date().toISOString().split('T')[0]
    })
    if (result.status === 'success') {
      updates.value.unshift({
        title: 'New Update',
        content: '',
        date: new Date().toISOString().split('T')[0]
      })
    }
  } catch (e) {
    console.error('Failed to add update:', e)
  } finally {
    addingUpdate.value = false
  }
}

async function handleAddCareer() {
  addingCareer.value = true
  try {
    const result = await addCareer({
      company: 'New Company',
      role: 'New Role',
      start_date: new Date().toISOString().split('T')[0],
      is_current: 1
    })
    if (result.status === 'success') {
      careers.value.unshift({
        name: result.name,
        company: 'New Company',
        role: 'New Role',
        start_date: new Date().toISOString().split('T')[0],
        is_current: 1
      })
    }
  } catch (e) {
    console.error('Failed to add career:', e)
  } finally {
    addingCareer.value = false
  }
}

async function handleAddEducation() {
  addingEducation.value = true
  try {
    const result = await addEducation({
      institution: 'New Institution',
      degree: 'New Degree',
      start_date: new Date().toISOString().split('T')[0],
      is_current: 1
    })
    if (result.status === 'success') {
      education.value.unshift({
        name: result.name,
        institution: 'New Institution',
        degree: 'New Degree',
        start_date: new Date().toISOString().split('T')[0],
        is_current: 1
      })
    }
  } catch (e) {
    console.error('Failed to add education:', e)
  } finally {
    addingEducation.value = false
  }
}

onMounted(async () => {
  try {
    const [aboutRes, updatesRes, careerRes, educationRes] = await Promise.all([
      getAbout(),
      getAllUpdates(),
      getCareer(),
      getEducation()
    ])
    
    if (aboutRes.status === 'success') data.value = aboutRes.data
    if (updatesRes.status === 'success') updates.value = updatesRes.data
    if (careerRes.status === 'success') careers.value = careerRes.data
    if (educationRes.status === 'success') education.value = educationRes.data
  } finally {
    loading.value = false
  }
})
</script>

<template>
  <div class="pt-12">
    <h1 class="text-2xl font-bold mb-6" style="font-family: var(--font-heading); color: var(--text-primary);">
      About
    </h1>
    
    <div v-if="loading" class="text-center py-10" style="color: var(--text-muted);">Loading...</div>
    
    <div v-else-if="data">
      <!-- About Intro -->
      <div class="mb-8">
        <!-- Edit mode: show rich text editor -->
        <div v-if="editMode" class="space-y-2">
          <label class="text-xs font-medium" style="color: var(--text-muted);">About Intro</label>
          <RichTextEditor
            v-model="data.about_intro"
            @blur="saveField('about_intro', data.about_intro)"
            placeholder="Write about yourself..."
          />
        </div>
        <!-- View mode: render HTML -->
        <div v-else-if="data.about_intro" class="prose-content text-sm leading-relaxed" style="color: var(--text-secondary);" v-html="data.about_intro"></div>
      </div>
      
      <!-- Contact Section (matching ContactPane design) -->
      <div class="card p-4 mb-8">
        <!-- Email -->
        <div class="flex flex-col sm:flex-row sm:items-center sm:justify-between gap-3 py-3 border-b" style="border-color: var(--border-color);">
          <div>
            <h3 class="text-xs font-medium mb-0.5" style="color: var(--text-muted);">Email</h3>
            <p class="text-sm break-all" style="color: var(--text-primary);">{{ data.email }}</p>
          </div>
          <div class="grid grid-cols-2 sm:flex gap-2 flex-shrink-0">
            <a :href="`mailto:${data.email}`" class="btn btn-secondary text-xs justify-center">
              <svg class="w-3.5 h-3.5 flex-shrink-0" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M3 8l7.89 5.26a2 2 0 002.22 0L21 8M5 19h14a2 2 0 002-2V7a2 2 0 00-2-2H5a2 2 0 00-2 2v10a2 2 0 002 2z" />
              </svg>
              Compose
            </a>
            <button @click="copyEmail" class="btn btn-secondary text-xs justify-center">
              <svg v-if="!copied" class="w-3.5 h-3.5 flex-shrink-0" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M8 16H6a2 2 0 01-2-2V6a2 2 0 012-2h8a2 2 0 012 2v2m-6 12h8a2 2 0 002-2v-8a2 2 0 00-2-2h-8a2 2 0 00-2 2v8a2 2 0 002 2z" />
              </svg>
              <svg v-else class="w-3.5 h-3.5 flex-shrink-0 text-green-500" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M5 13l4 4L19 7" />
              </svg>
              {{ copied ? 'Copied!' : 'Copy' }}
            </button>
          </div>
        </div>
        
        <!-- Book a Time -->
        <div v-if="data.calendly_url" class="flex items-center justify-between py-3 border-b" style="border-color: var(--border-color);">
          <div>
            <h3 class="text-xs font-medium mb-0.5" style="color: var(--text-muted);">Book a Time</h3>
            <p class="text-xs" style="color: var(--text-secondary);">Live conversations are always best</p>
          </div>
          <a :href="data.calendly_url" target="_blank" class="btn btn-primary text-xs">
            <svg class="w-3.5 h-3.5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M8 7V3m8 4V3m-9 8h10M5 21h14a2 2 0 002-2V7a2 2 0 00-2-2H5a2 2 0 00-2 2v12a2 2 0 002 2z" />
            </svg>
            Book
          </a>
        </div>
        
        <!-- Social Links -->
        <div v-if="data.social_links?.length" class="py-3">
          <div class="flex items-center justify-between mb-2">
            <div>
              <h3 class="text-xs font-medium mb-0.5" style="color: var(--text-muted);">Stay in Touch</h3>
              <p class="text-xs" style="color: var(--text-secondary);">Connect with me online</p>
            </div>
          </div>
          <div class="flex flex-wrap gap-2">
            <a 
              v-for="link in data.social_links" 
              :key="link.platform"
              :href="link.url" 
              target="_blank" 
              class="btn btn-secondary text-xs flex-1 sm:flex-none min-w-[calc(50%-0.25rem)] sm:min-w-0"
              :title="link.platform"
            >
              <SocialIcon :platform="link.platform" size="3.5" />
              <span class="truncate">{{ link.platform }}</span>
            </a>
          </div>
        </div>
      </div>
      
      <!-- Tabs Section -->
      <div class="border-b mb-6 overflow-x-auto" style="border-color: var(--border-color);">
        <nav class="flex gap-4 sm:gap-6 min-w-max">
          <button
            v-for="tab in tabs"
            :key="tab.id"
            @click="setTab(tab.id)"
            class="flex items-center gap-1.5 sm:gap-2 pb-3 text-xs font-medium transition-colors border-b-2 -mb-px whitespace-nowrap"
            :style="{
              borderColor: activeTab === tab.id ? 'var(--text-primary)' : 'transparent',
              color: activeTab === tab.id ? 'var(--text-primary)' : 'var(--text-muted)'
            }"
          >
            <!-- Icons -->
            <svg v-if="tab.icon === 'bell'" class="w-3.5 h-3.5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M15 17h5l-1.405-1.405A2.032 2.032 0 0118 14.158V11a6.002 6.002 0 00-4-5.659V5a2 2 0 10-4 0v.341C7.67 6.165 6 8.388 6 11v3.159c0 .538-.214 1.055-.595 1.436L4 17h5m6 0v1a3 3 0 11-6 0v-1m6 0H9" />
            </svg>
            <svg v-else-if="tab.icon === 'briefcase'" class="w-3.5 h-3.5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M21 13.255A23.931 23.931 0 0112 15c-3.183 0-6.22-.62-9-1.745M16 6V4a2 2 0 00-2-2h-4a2 2 0 00-2 2v2m4 6h.01M5 20h14a2 2 0 002-2V8a2 2 0 00-2-2H5a2 2 0 00-2 2v10a2 2 0 002 2z" />
            </svg>
            <svg v-else-if="tab.icon === 'academic'" class="w-3.5 h-3.5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 14l9-5-9-5-9 5 9 5z" />
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 14l6.16-3.422a12.083 12.083 0 01.665 6.479A11.952 11.952 0 0012 20.055a11.952 11.952 0 00-6.824-2.998 12.078 12.078 0 01.665-6.479L12 14z" />
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 14l9-5-9-5-9 5 9 5zm0 0l6.16-3.422a12.083 12.083 0 01.665 6.479A11.952 11.952 0 0012 20.055a11.952 11.952 0 00-6.824-2.998 12.078 12.078 0 01.665-6.479L12 14zm-4 6v-7.5l4-2.222" />
            </svg>
            <SocialIcon v-else-if="tab.icon === 'linkedin'" platform="LinkedIn" size="3.5" />
            <SocialIcon v-else-if="tab.icon === 'instagram'" platform="Instagram" size="3.5" />
            {{ tab.label }}
          </button>
        </nav>
      </div>
      
      <!-- Tab Content -->
      <div>
        <!-- Updates Tab -->
        <div v-if="activeTab === 'updates'" class="space-y-3">
          <!-- Add New Button -->
          <button
            v-if="editMode"
            @click="handleAddUpdate"
            :disabled="addingUpdate"
            class="w-full py-3 rounded-lg border-2 border-dashed text-xs font-medium transition-colors hover:border-solid"
            style="border-color: var(--border-color); color: var(--text-muted);"
          >
            <svg class="w-4 h-4 inline-block mr-1" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 4v16m8-8H4" />
            </svg>
            {{ addingUpdate ? 'Adding...' : 'Add New Update' }}
          </button>
          
          <!-- Editable cards in edit mode -->
          <template v-if="editMode">
            <EditableUpdateCard
              v-for="(update, index) in updates"
              :key="index"
              :index="index"
              :title="update.title"
              :content="update.content"
              :date="update.date"
              :icon="update.icon"
              :url="update.url"
              :isExternal="update.is_external"
              @updated="Object.assign(updates[index], $event)"
              @deleted="updates.splice(index, 1)"
            />
          </template>
          <!-- Regular cards in view mode -->
          <template v-else>
            <UpdateCard
              v-for="(update, index) in updates"
              :key="index"
              :title="update.title"
              :content="update.content"
              :date="update.date"
              :icon="update.icon"
              :url="update.url"
              :isExternal="update.is_external"
            />
          </template>
          <p v-if="!updates.length && !editMode" class="text-sm" style="color: var(--text-muted);">No updates yet.</p>
        </div>
        
        <!-- Career Tab - Timeline Layout -->
        <div v-else-if="activeTab === 'career'" class="space-y-3">
          <!-- Add New Button -->
          <button
            v-if="editMode"
            @click="handleAddCareer"
            :disabled="addingCareer"
            class="w-full py-3 rounded-lg border-2 border-dashed text-xs font-medium transition-colors hover:border-solid"
            style="border-color: var(--border-color); color: var(--text-muted);"
          >
            <svg class="w-4 h-4 inline-block mr-1" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 4v16m8-8H4" />
            </svg>
            {{ addingCareer ? 'Adding...' : 'Add New Career Experience' }}
          </button>
          
          <div v-if="careers.length" class="relative">
            <div 
              v-for="(career, index) in careers" 
              :key="career.name"
              class="relative flex gap-3 sm:gap-6 pb-8 last:pb-0"
            >
              <!-- Date column (left side) - hidden on mobile -->
              <div class="hidden sm:block w-24 flex-shrink-0 text-right pt-1">
                <span class="text-xs font-medium" style="color: var(--text-muted);">
                  {{ new Date(career.start_date).getFullYear() }} - {{ career.end_date ? new Date(career.end_date).getFullYear() : 'Present' }}
                </span>
              </div>
              
              <!-- Timeline line and node -->
              <div class="relative flex flex-col items-center">
                <!-- Node -->
                <div 
                  class="w-3 h-3 rounded-full flex-shrink-0 z-10"
                  :style="{
                    backgroundColor: career.is_current ? 'var(--text-primary)' : 'var(--text-muted)',
                    border: '2px solid var(--bg-primary)'
                  }"
                ></div>
                <!-- Vertical line (not on last item) -->
                <div 
                  v-if="index < careers.length - 1"
                  class="w-0.5 flex-grow mt-1"
                  style="background-color: var(--border-color);"
                ></div>
              </div>
              
              <!-- Career card - use editable in edit mode -->
              <div class="flex-1 -mt-1">
                <EditableCareerCard
                  v-if="editMode"
                  :career="career"
                  @updated="Object.assign(careers[index], $event)"
                  @deleted="careers.splice(index, 1)"
                  @view="selectedCareer = career"
                />
                <button
                  v-else
                  @click="selectedCareer = career"
                  class="w-full text-left card p-3 hover:border-[var(--text-muted)] transition-colors"
                >
                  <div class="flex items-start gap-3">
                    <img 
                      v-if="career.company_logo"
                      :src="career.company_logo"
                      :alt="career.company"
                      class="w-10 h-10 rounded-lg object-cover flex-shrink-0"
                    />
                    <div 
                      v-else 
                      class="w-10 h-10 rounded-lg flex items-center justify-center text-sm font-bold flex-shrink-0"
                      style="background-color: var(--bg-tertiary); color: var(--text-muted);"
                    >
                      {{ career.company?.charAt(0) }}
                    </div>
                    <div class="flex-1 min-w-0">
                      <!-- Mobile date -->
                      <p class="text-[10px] mb-1 sm:hidden" style="color: var(--text-muted);">
                        {{ new Date(career.start_date).getFullYear() }} - {{ career.end_date ? new Date(career.end_date).getFullYear() : 'Present' }}
                      </p>
                      <div class="flex flex-wrap items-center gap-2 mb-1">
                        <h3 class="text-sm font-medium" style="color: var(--text-primary);">{{ career.role }}</h3>
                        <span 
                          v-if="career.is_current" 
                          class="px-1.5 py-0.5 rounded text-[10px]"
                          style="background-color: var(--bg-tertiary); color: var(--text-muted);"
                        >
                          Current
                        </span>
                      </div>
                      <p class="text-xs mb-1" style="color: var(--text-secondary);">{{ career.company }}</p>
                      <p v-if="career.location" class="text-[10px]" style="color: var(--text-muted);">{{ career.location }}</p>
                    </div>
                  </div>
                </button>
              </div>
            </div>
          </div>
          <p v-else-if="!editMode" class="text-sm" style="color: var(--text-muted);">No career experiences yet.</p>
        </div>
        
        <!-- Education Tab - Timeline Layout -->
        <div v-else-if="activeTab === 'education'" class="space-y-3">
          <!-- Add New Button -->
          <button
            v-if="editMode"
            @click="handleAddEducation"
            :disabled="addingEducation"
            class="w-full py-3 rounded-lg border-2 border-dashed text-xs font-medium transition-colors hover:border-solid"
            style="border-color: var(--border-color); color: var(--text-muted);"
          >
            <svg class="w-4 h-4 inline-block mr-1" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 4v16m8-8H4" />
            </svg>
            {{ addingEducation ? 'Adding...' : 'Add New Education Entry' }}
          </button>
          
          <div v-if="education.length" class="relative">
            <div 
              v-for="(edu, index) in education" 
              :key="edu.name"
              class="relative flex gap-3 sm:gap-6 pb-8 last:pb-0"
            >
              <!-- Date column (left side) - hidden on mobile -->
              <div class="hidden sm:block w-24 flex-shrink-0 text-right pt-1">
                <span class="text-xs font-medium" style="color: var(--text-muted);">
                  {{ new Date(edu.start_date).getFullYear() }} - {{ edu.end_date ? new Date(edu.end_date).getFullYear() : 'Present' }}
                </span>
              </div>
              
              <!-- Timeline line and node -->
              <div class="relative flex flex-col items-center">
                <!-- Node -->
                <div 
                  class="w-3 h-3 rounded-full flex-shrink-0 z-10"
                  :style="{
                    backgroundColor: edu.is_current ? 'var(--text-primary)' : 'var(--text-muted)',
                    border: '2px solid var(--bg-primary)'
                  }"
                ></div>
                <!-- Vertical line (not on last item) -->
                <div 
                  v-if="index < education.length - 1"
                  class="w-0.5 flex-grow mt-1"
                  style="background-color: var(--border-color);"
                ></div>
              </div>
              
              <!-- Education card - use editable in edit mode -->
              <div class="flex-1 -mt-1">
                <EditableEducationCard
                  v-if="editMode"
                  :education="edu"
                  @updated="Object.assign(education[index], $event)"
                  @deleted="education.splice(index, 1)"
                  @view="selectedEducation = edu"
                />
                <button
                  v-else
                  @click="selectedEducation = edu"
                  class="w-full text-left card p-3 hover:border-[var(--text-muted)] transition-colors"
                >
                  <div class="flex items-start gap-3">
                    <img 
                      v-if="edu.institution_logo"
                      :src="edu.institution_logo"
                      :alt="edu.institution"
                      class="w-10 h-10 rounded-lg object-cover flex-shrink-0"
                    />
                    <div 
                      v-else 
                      class="w-10 h-10 rounded-lg flex items-center justify-center text-sm font-bold flex-shrink-0"
                      style="background-color: var(--bg-tertiary); color: var(--text-muted);"
                    >
                      {{ edu.institution?.charAt(0) }}
                    </div>
                    <div class="flex-1 min-w-0">
                      <!-- Mobile date -->
                      <p class="text-[10px] mb-1 sm:hidden" style="color: var(--text-muted);">
                        {{ new Date(edu.start_date).getFullYear() }} - {{ edu.end_date ? new Date(edu.end_date).getFullYear() : 'Present' }}
                      </p>
                      <div class="flex flex-wrap items-center gap-2 mb-1">
                        <h3 class="text-sm font-medium" style="color: var(--text-primary);">{{ edu.degree }}</h3>
                        <span 
                          v-if="edu.is_current" 
                          class="px-1.5 py-0.5 rounded text-[10px]"
                          style="background-color: var(--bg-tertiary); color: var(--text-muted);"
                        >
                          Current
                        </span>
                      </div>
                      <p class="text-xs mb-1" style="color: var(--text-secondary);">{{ edu.institution }}</p>
                      <p v-if="edu.field_of_study" class="text-[10px]" style="color: var(--text-muted);">{{ edu.field_of_study }}</p>
                    </div>
                  </div>
                </button>
              </div>
            </div>
          </div>
          <p v-else-if="!editMode" class="text-sm" style="color: var(--text-muted);">No education entries yet.</p>
        </div>
        
        <!-- LinkedIn Tab -->
        <div v-else-if="activeTab === 'linkedin'">
          <div v-if="data.linkedin_embeds?.length" class="space-y-4">
            <div v-for="(embed, idx) in data.linkedin_embeds" :key="idx" v-html="embed" class="linkedin-embed"></div>
          </div>
          <p v-else class="text-sm" style="color: var(--text-muted);">No LinkedIn posts embedded yet.</p>
        </div>
        
        <!-- Instagram Tab -->
        <div v-else-if="activeTab === 'instagram'">
          <div v-if="data.instagram_embeds?.length" class="grid grid-cols-2 gap-4">
            <div v-for="(embed, idx) in data.instagram_embeds" :key="idx" v-html="embed" class="instagram-embed"></div>
          </div>
          <p v-else class="text-sm" style="color: var(--text-muted);">No Instagram posts embedded yet.</p>
        </div>
      </div>
    </div>
    
    <!-- Career Popup -->
    <CareerPopup v-if="selectedCareer" :career="selectedCareer" @close="selectedCareer = null" />
    
    <!-- Education Popup -->
    <EducationPopup v-if="selectedEducation" :education="selectedEducation" @close="selectedEducation = null" />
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
.prose-content :deep(ul), .prose-content :deep(ol) {
  margin-left: 1.5rem;
  margin-bottom: 0.75rem;
}
</style>
