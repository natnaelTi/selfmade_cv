<script setup>
import { ref, onMounted, computed, watch } from 'vue'
import { useRouter } from 'vue-router'
import { 
  purgeSampleData, 
  regenerateSampleData, 
  checkUserAccess, 
  getCvSiteSettings,
  saveSiteSettings 
} from '@/data/api'
import RichTextEditor from '@/components/RichTextEditor.vue'

const router = useRouter()
const hasAccess = ref(false)
const loading = ref(true)
const settingsLoading = ref(true)
const saving = ref({})
const message = ref('')
const messageType = ref('success')
const activeTab = ref('profile')

// Sample data actions
const purging = ref(false)
const regenerating = ref(false)

// Settings data
const settings = ref({})
const artists = ref([])
const blogPosts = ref([])

const tabs = [
  { id: 'profile', label: 'Profile' },
  { id: 'branding', label: 'Branding' },
  { id: 'pages', label: 'Pages' },
  { id: 'intros', label: 'Page Intros' },
  { id: 'studio', label: 'Studio' },
  { id: 'embeds', label: 'Embeds' },
  { id: 'data', label: 'Sample Data' },
]

onMounted(async () => {
  try {
    const response = await checkUserAccess()
    if (response.status === 'success') {
      hasAccess.value = response.data.has_access
      if (response.data.is_guest || !response.data.has_access) {
        router.replace('/')
        return
      }
    }
  } catch {
    router.replace('/')
    return
  } finally {
    loading.value = false
  }
  
  await loadSettings()
})

async function loadSettings() {
  settingsLoading.value = true
  try {
    const response = await getCvSiteSettings()
    if (response.status === 'success') {
      settings.value = response.data
      artists.value = response.data.artists || []
      blogPosts.value = response.data.blog_posts || []
    }
  } catch (e) {
    console.error('Failed to load settings:', e)
  } finally {
    settingsLoading.value = false
  }
}

async function saveField(field, value) {
  saving.value[field] = true
  try {
    const response = await saveSiteSettings(field, value)
    if (response.status === 'success') {
      settings.value[field] = value
      showMessage('Saved successfully', 'success')
    } else {
      showMessage(response.message || 'Failed to save', 'error')
    }
  } catch (e) {
    showMessage('Failed to save', 'error')
  } finally {
    saving.value[field] = false
  }
}

function showMessage(msg, type = 'success') {
  message.value = msg
  messageType.value = type
  setTimeout(() => {
    message.value = ''
  }, 3000)
}

async function handlePurge() {
  if (!confirm('Are you sure you want to purge all sample data? This cannot be undone.')) return
  
  purging.value = true
  try {
    const response = await purgeSampleData()
    showMessage(response.message || 'Sample data purged successfully', 'success')
  } catch (e) {
    showMessage(e.message || 'Failed to purge sample data', 'error')
  } finally {
    purging.value = false
  }
}

async function handleRegenerate() {
  if (!confirm('This will delete existing sample data and create new entries. Continue?')) return
  
  regenerating.value = true
  try {
    const response = await regenerateSampleData()
    showMessage(response.message || 'Sample data regenerated successfully', 'success')
  } catch (e) {
    showMessage(e.message || 'Failed to regenerate sample data', 'error')
  } finally {
    regenerating.value = false
  }
}

// Page visibility options
const pageOptions = [
  { field: 'about_enabled', label: 'About' },
  { field: 'projects_enabled', label: 'Projects' },
  { field: 'writing_enabled', label: 'Writing' },
  { field: 'investments_enabled', label: 'Investments' },
  { field: 'studio_enabled', label: 'Studio' },
  { field: 'reading_enabled', label: 'Reading List' },
  { field: 'aesthetic_goods_enabled', label: 'Aesthetic Goods' },
  { field: 'talent_enabled', label: 'Talent' },
  { field: 'newsletters_enabled', label: 'Newsletters' },
  { field: 'podcasts_enabled', label: 'Podcasts' },
]

// Page intro fields
const introFields = [
  { field: 'about_intro', label: 'About Page' },
  { field: 'projects_intro', label: 'Projects Page' },
  { field: 'writing_intro', label: 'Writing Page' },
  { field: 'investments_intro', label: 'Investments Page' },
  { field: 'reading_intro', label: 'Reading List Page' },
  { field: 'aesthetic_goods_intro', label: 'Aesthetic Goods Page' },
  { field: 'talent_intro', label: 'Talent Page' },
  { field: 'newsletters_intro', label: 'Newsletters Page' },
  { field: 'podcasts_intro', label: 'Podcasts Page' },
]

const expandedIntro = ref(null)

function toggleIntro(field) {
  expandedIntro.value = expandedIntro.value === field ? null : field
}
</script>

<template>
  <div class="pt-12">
    <div v-if="loading" class="text-center py-10" style="color: var(--text-muted);">Loading...</div>
    
    <div v-else-if="hasAccess">
      <h1 class="text-2xl font-bold mb-2" style="font-family: var(--font-heading); color: var(--text-primary);">Settings</h1>
      <p class="text-sm mb-6" style="color: var(--text-secondary);">Manage your CV site configuration</p>
      
      <!-- Toast Message -->
      <div
        v-if="message"
        class="fixed top-4 right-4 z-50 px-4 py-2 rounded-lg text-sm shadow-lg transition-all"
        :style="{
          backgroundColor: messageType === 'success' ? 'rgba(34, 197, 94, 0.95)' : 'rgba(239, 68, 68, 0.95)',
          color: 'white'
        }"
      >
        {{ message }}
      </div>
      
      <!-- Tabs -->
      <div class="flex flex-wrap gap-1 mb-6 border-b" style="border-color: var(--border-color);">
        <button
          v-for="tab in tabs"
          :key="tab.id"
          @click="activeTab = tab.id"
          class="px-3 py-2 text-xs font-medium transition-colors -mb-px"
          :style="{
            color: activeTab === tab.id ? 'var(--text-primary)' : 'var(--text-muted)',
            borderBottom: activeTab === tab.id ? '2px solid var(--text-primary)' : '2px solid transparent'
          }"
        >
          {{ tab.label }}
        </button>
      </div>
      
      <div v-if="settingsLoading" class="text-center py-10" style="color: var(--text-muted);">Loading settings...</div>
      
      <template v-else>
        <!-- Profile Tab -->
        <div v-show="activeTab === 'profile'" class="space-y-6">
          <div class="card p-4">
            <h3 class="text-sm font-semibold mb-4" style="color: var(--text-primary);">Basic Information</h3>
            
            <div class="grid grid-cols-1 sm:grid-cols-2 gap-4">
              <div>
                <label class="text-xs font-medium mb-1 block" style="color: var(--text-muted);">Owner Name *</label>
                <input
                  :value="settings.owner_name"
                  @change="saveField('owner_name', $event.target.value)"
                  type="text"
                  class="input-field"
                  placeholder="Your name"
                />
              </div>
              <div>
                <label class="text-xs font-medium mb-1 block" style="color: var(--text-muted);">Slogan</label>
                <input
                  :value="settings.slogan"
                  @change="saveField('slogan', $event.target.value)"
                  type="text"
                  class="input-field"
                  placeholder="Your tagline"
                />
              </div>
              <div>
                <label class="text-xs font-medium mb-1 block" style="color: var(--text-muted);">Email</label>
                <input
                  :value="settings.email"
                  @change="saveField('email', $event.target.value)"
                  type="email"
                  class="input-field"
                  placeholder="your@email.com"
                />
              </div>
              <div>
                <label class="text-xs font-medium mb-1 block" style="color: var(--text-muted);">Calendly URL</label>
                <input
                  :value="settings.calendly_url"
                  @change="saveField('calendly_url', $event.target.value)"
                  type="url"
                  class="input-field"
                  placeholder="https://calendly.com/..."
                />
              </div>
            </div>
          </div>
          
          <div class="card p-4">
            <h3 class="text-sm font-semibold mb-4" style="color: var(--text-primary);">Profile Pictures</h3>
            <p class="text-xs mb-4" style="color: var(--text-muted);">Upload images via Frappe Desk for full control, or paste image URLs here.</p>
            
            <div class="grid grid-cols-1 sm:grid-cols-2 gap-4">
              <div>
                <label class="text-xs font-medium mb-1 block" style="color: var(--text-muted);">Profile Picture (Light Mode)</label>
                <input
                  :value="settings.profile_picture"
                  @change="saveField('profile_picture', $event.target.value)"
                  type="text"
                  class="input-field"
                  placeholder="/files/profile.jpg"
                />
                <img v-if="settings.profile_picture" :src="settings.profile_picture" class="mt-2 w-16 h-16 rounded-lg object-cover" />
              </div>
              <div>
                <label class="text-xs font-medium mb-1 block" style="color: var(--text-muted);">Profile Picture (Dark Mode)</label>
                <input
                  :value="settings.profile_picture_dark"
                  @change="saveField('profile_picture_dark', $event.target.value)"
                  type="text"
                  class="input-field"
                  placeholder="/files/profile-dark.jpg"
                />
                <img v-if="settings.profile_picture_dark" :src="settings.profile_picture_dark" class="mt-2 w-16 h-16 rounded-lg object-cover" />
              </div>
            </div>
          </div>
          
          <div class="card p-4">
            <h3 class="text-sm font-semibold mb-4" style="color: var(--text-primary);">Homepage</h3>
            
            <div class="mb-4">
              <label class="text-xs font-medium mb-1 block" style="color: var(--text-muted);">Navigation Tip Text</label>
              <input
                :value="settings.homepage_tip"
                @change="saveField('homepage_tip', $event.target.value)"
                type="text"
                class="input-field"
                placeholder="Below are some tips to help you navigate my website."
              />
            </div>
            
            <div>
              <label class="text-xs font-medium mb-1 block" style="color: var(--text-muted);">Featured Blog Post</label>
              <select
                :value="settings.featured_post"
                @change="saveField('featured_post', $event.target.value)"
                class="input-field"
              >
                <option value="">None</option>
                <option v-for="post in blogPosts" :key="post.name" :value="post.name">
                  {{ post.title }}
                </option>
              </select>
            </div>
          </div>
        </div>
        
        <!-- Branding Tab -->
        <div v-show="activeTab === 'branding'" class="space-y-6">
          <div class="card p-4">
            <h3 class="text-sm font-semibold mb-4" style="color: var(--text-primary);">Site URL</h3>
            
            <div>
              <label class="text-xs font-medium mb-1 block" style="color: var(--text-muted);">Site URL Path</label>
              <input
                :value="settings.site_path"
                @change="saveField('site_path', $event.target.value)"
                type="text"
                class="input-field"
                placeholder="Leave empty for root URL"
              />
              <p class="text-[10px] mt-1" style="color: var(--text-muted);">Changes require server restart.</p>
            </div>
          </div>
          
          <div class="card p-4">
            <h3 class="text-sm font-semibold mb-4" style="color: var(--text-primary);">Favicon & Logos</h3>
            
            <div class="space-y-4">
              <div>
                <label class="text-xs font-medium mb-1 block" style="color: var(--text-muted);">Favicon</label>
                <input
                  :value="settings.favicon"
                  @change="saveField('favicon', $event.target.value)"
                  type="text"
                  class="input-field"
                  placeholder="/files/favicon.ico"
                />
              </div>
              
              <div class="grid grid-cols-1 sm:grid-cols-2 gap-4">
                <div>
                  <label class="text-xs font-medium mb-1 block" style="color: var(--text-muted);">Header Logo (Light)</label>
                  <input
                    :value="settings.header_logo"
                    @change="saveField('header_logo', $event.target.value)"
                    type="text"
                    class="input-field"
                    placeholder="/files/logo.png"
                  />
                  <img v-if="settings.header_logo" :src="settings.header_logo" class="mt-2 h-8 object-contain" />
                </div>
                <div>
                  <label class="text-xs font-medium mb-1 block" style="color: var(--text-muted);">Header Logo (Dark)</label>
                  <input
                    :value="settings.header_logo_dark"
                    @change="saveField('header_logo_dark', $event.target.value)"
                    type="text"
                    class="input-field"
                    placeholder="/files/logo-dark.png"
                  />
                  <img v-if="settings.header_logo_dark" :src="settings.header_logo_dark" class="mt-2 h-8 object-contain" />
                </div>
                <div>
                  <label class="text-xs font-medium mb-1 block" style="color: var(--text-muted);">Sidebar Logo (Light)</label>
                  <input
                    :value="settings.sidebar_logo"
                    @change="saveField('sidebar_logo', $event.target.value)"
                    type="text"
                    class="input-field"
                    placeholder="/files/sidebar-logo.png"
                  />
                  <img v-if="settings.sidebar_logo" :src="settings.sidebar_logo" class="mt-2 h-8 object-contain" />
                </div>
                <div>
                  <label class="text-xs font-medium mb-1 block" style="color: var(--text-muted);">Sidebar Logo (Dark)</label>
                  <input
                    :value="settings.sidebar_logo_dark"
                    @change="saveField('sidebar_logo_dark', $event.target.value)"
                    type="text"
                    class="input-field"
                    placeholder="/files/sidebar-logo-dark.png"
                  />
                  <img v-if="settings.sidebar_logo_dark" :src="settings.sidebar_logo_dark" class="mt-2 h-8 object-contain" />
                </div>
              </div>
            </div>
          </div>
        </div>
        
        <!-- Pages Tab -->
        <div v-show="activeTab === 'pages'" class="space-y-6">
          <div class="card p-4">
            <h3 class="text-sm font-semibold mb-4" style="color: var(--text-primary);">Page Visibility</h3>
            <p class="text-xs mb-4" style="color: var(--text-muted);">Enable or disable pages in the navigation.</p>
            
            <div class="grid grid-cols-2 sm:grid-cols-3 md:grid-cols-5 gap-3">
              <label 
                v-for="page in pageOptions" 
                :key="page.field"
                class="flex items-center gap-2 p-2 rounded-lg cursor-pointer transition-colors"
                :style="{ backgroundColor: settings[page.field] ? 'var(--bg-tertiary)' : 'transparent' }"
              >
                <input
                  type="checkbox"
                  :checked="settings[page.field]"
                  @change="saveField(page.field, $event.target.checked ? 1 : 0)"
                  class="w-4 h-4"
                />
                <span class="text-xs" style="color: var(--text-secondary);">{{ page.label }}</span>
              </label>
            </div>
          </div>
        </div>
        
        <!-- Page Intros Tab -->
        <div v-show="activeTab === 'intros'" class="space-y-3">
          <p class="text-xs mb-4" style="color: var(--text-muted);">
            Add introductory text that appears at the top of each page. Click to expand and edit.
          </p>
          
          <div 
            v-for="intro in introFields" 
            :key="intro.field"
            class="card overflow-hidden"
          >
            <button
              @click="toggleIntro(intro.field)"
              class="w-full flex items-center justify-between p-3 text-left"
              style="color: var(--text-primary);"
            >
              <span class="text-sm font-medium">{{ intro.label }}</span>
              <div class="flex items-center gap-2">
                <span 
                  v-if="settings[intro.field]" 
                  class="text-[10px] px-2 py-0.5 rounded"
                  style="background-color: var(--bg-tertiary); color: var(--text-muted);"
                >
                  Has content
                </span>
                <svg 
                  class="w-4 h-4 transition-transform" 
                  :class="{ 'rotate-180': expandedIntro === intro.field }"
                  fill="none" stroke="currentColor" viewBox="0 0 24 24"
                >
                  <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M19 9l-7 7-7-7" />
                </svg>
              </div>
            </button>
            
            <div v-if="expandedIntro === intro.field" class="p-3 pt-0">
              <RichTextEditor
                :modelValue="settings[intro.field] || ''"
                @update:modelValue="saveField(intro.field, $event)"
                :placeholder="`Introduction for ${intro.label}...`"
              />
            </div>
          </div>
        </div>
        
        <!-- Studio Tab -->
        <div v-show="activeTab === 'studio'" class="space-y-6">
          <div class="card p-4">
            <h3 class="text-sm font-semibold mb-4" style="color: var(--text-primary);">Studio Integration</h3>
            <p class="text-xs mb-4" style="color: var(--text-muted);">
              Configure your studio page. Requires the selfmade_artist app to be installed.
            </p>
            
            <div class="space-y-4">
              <div>
                <label class="text-xs font-medium mb-1 block" style="color: var(--text-muted);">Select Artist</label>
                <select
                  :value="settings.studio_artist"
                  @change="saveField('studio_artist', $event.target.value)"
                  class="input-field"
                  :disabled="!artists.length"
                >
                  <option value="">{{ artists.length ? 'Select an artist...' : 'No artists available' }}</option>
                  <option v-for="artist in artists" :key="artist.name" :value="artist.name">
                    {{ artist.full_name || artist.name }}
                  </option>
                </select>
              </div>
              
              <div>
                <label class="text-xs font-medium mb-1 block" style="color: var(--text-muted);">Studio Website URL</label>
                <input
                  :value="settings.studio_url"
                  @change="saveField('studio_url', $event.target.value)"
                  type="url"
                  class="input-field"
                  placeholder="https://yourstudio.com"
                />
              </div>
              
              <div>
                <label class="text-xs font-medium mb-1 block" style="color: var(--text-muted);">Studio Page Introduction</label>
                <RichTextEditor
                  :modelValue="settings.studio_intro || ''"
                  @update:modelValue="saveField('studio_intro', $event)"
                  placeholder="Brief intro text for the studio page..."
                />
              </div>
              
              <div>
                <label class="text-xs font-medium mb-1 block" style="color: var(--text-muted);">
                  Artist Bio
                  <span class="font-normal" style="color: var(--text-muted);">(auto-filled from selected artist, editable)</span>
                </label>
                <RichTextEditor
                  :modelValue="settings.studio_bio || ''"
                  @update:modelValue="saveField('studio_bio', $event)"
                  placeholder="Artist biography..."
                />
              </div>
            </div>
          </div>
        </div>
        
        <!-- Embeds Tab -->
        <div v-show="activeTab === 'embeds'" class="space-y-6">
          <div class="card p-4">
            <h3 class="text-sm font-semibold mb-4" style="color: var(--text-primary);">Social Embeds</h3>
            <p class="text-xs mb-4" style="color: var(--text-muted);">
              Add embed codes for social media posts. One code per line.
            </p>
            
            <div class="space-y-4">
              <div>
                <label class="text-xs font-medium mb-1 block" style="color: var(--text-muted);">LinkedIn Embed Codes</label>
                <textarea
                  :value="settings.linkedin_embed_codes"
                  @change="saveField('linkedin_embed_codes', $event.target.value)"
                  class="input-field min-h-[100px]"
                  placeholder="Paste LinkedIn embed codes here, one per line..."
                ></textarea>
              </div>
              
              <div>
                <label class="text-xs font-medium mb-1 block" style="color: var(--text-muted);">Instagram Embed Codes</label>
                <textarea
                  :value="settings.instagram_embed_codes"
                  @change="saveField('instagram_embed_codes', $event.target.value)"
                  class="input-field min-h-[100px]"
                  placeholder="Paste Instagram embed codes here, one per line..."
                ></textarea>
              </div>
            </div>
          </div>
        </div>
        
        <!-- Sample Data Tab -->
        <div v-show="activeTab === 'data'" class="space-y-6">
          <div class="card p-4">
            <h3 class="text-sm font-semibold mb-3" style="color: var(--text-primary);">Sample Data</h3>
            <p class="text-xs mb-4" style="color: var(--text-secondary);">
              Manage the sample data that was seeded during installation.
            </p>
            
            <div class="flex gap-3">
              <button
                @click="handleRegenerate"
                :disabled="regenerating"
                class="btn btn-primary text-xs"
              >
                {{ regenerating ? 'Regenerating...' : 'Regenerate Sample Data' }}
              </button>
              
              <button
                @click="handlePurge"
                :disabled="purging"
                class="text-xs px-3 py-1.5 rounded-lg font-medium transition-colors"
                style="background-color: rgb(239, 68, 68); color: white;"
              >
                {{ purging ? 'Purging...' : 'Purge Sample Data' }}
              </button>
            </div>
          </div>
          
          <div class="card p-4">
            <h3 class="text-sm font-semibold mb-3" style="color: var(--text-primary);">Frappe Desk</h3>
            <p class="text-xs mb-4" style="color: var(--text-secondary);">
              Access the Frappe Desk to manage all content with full control.
            </p>
            <a
              href="/app/cv-site-settings"
              target="_blank"
              class="btn btn-secondary text-xs inline-flex items-center gap-1"
            >
              <svg class="w-3.5 h-3.5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M10 6H6a2 2 0 00-2 2v10a2 2 0 002 2h10a2 2 0 002-2v-4M14 4h6m0 0v6m0-6L10 14" />
              </svg>
              Open CV Site Settings in Desk
            </a>
          </div>
        </div>
      </template>
    </div>
    
    <div v-else class="text-center py-10">
      <p class="text-sm" style="color: var(--text-muted);">You don't have access to this page.</p>
    </div>
  </div>
</template>

<style scoped>
.input-field {
  width: 100%;
  padding: 0.5rem 0.75rem;
  border-radius: 0.5rem;
  font-size: 0.875rem;
  background-color: var(--bg-tertiary);
  color: var(--text-primary);
  border: 1px solid var(--border-color);
  transition: border-color 0.15s;
}

.input-field:focus {
  outline: none;
  border-color: var(--text-muted);
}

.input-field:disabled {
  opacity: 0.5;
  cursor: not-allowed;
}

.input-field::placeholder {
  color: var(--text-muted);
}
</style>
