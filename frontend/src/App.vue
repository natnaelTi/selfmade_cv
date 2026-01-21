<script setup>
import { onMounted, onUnmounted, ref, computed, watch, provide } from 'vue'
import { useRouter, useRoute } from 'vue-router'
import NavBar from './components/NavBar.vue'
import ThemeToggle from './components/ThemeToggle.vue'
import ContactPane from './components/ContactPane.vue'
import LoginPane from './components/LoginPane.vue'
import { initTheme, isDarkMode } from './utils/theme'
import { checkUserAccess, getHome, logout as apiLogout } from './data/api'

const router = useRouter()
const route = useRoute()
const showContact = ref(false)
const showLogin = ref(false)
const showSettings = ref(false)
const isGuest = ref(true)
const canEdit = ref(false)
const editMode = ref(false)
const currentUser = ref(null)
const currentUserFullName = ref(null)
const currentUserImage = ref(null)
const studioEnabled = ref(false)
const sidebarCollapsed = ref(false)
const mobileMenuOpen = ref(false)
const isMobile = ref(false)
const headerLogoLight = ref(null)
const headerLogoDark = ref(null)
const sidebarLogoLight = ref(null)
const sidebarLogoDark = ref(null)
const favicon = ref(null)
const initials = ref('CV')
const pagesEnabled = ref({})

// Provide edit mode to all child components
provide('editMode', editMode)
provide('canEdit', canEdit)

const headerLogo = computed(() => {
  if (isDarkMode.value && headerLogoDark.value) {
    return headerLogoDark.value
  }
  return headerLogoLight.value
})

const sidebarLogo = computed(() => {
  if (isDarkMode.value && sidebarLogoDark.value) {
    return sidebarLogoDark.value
  }
  return sidebarLogoLight.value
})

const keyMap = {
  '1': { path: '/', pageKey: null },
  '2': { path: '/about', pageKey: 'about' },
  '3': { path: '/projects', pageKey: 'projects' },
  '4': { path: '/writing', pageKey: 'writing' },
  '5': { path: '/investments', pageKey: 'investments' },
  '6': { path: '/studio', pageKey: 'studio' },
  '7': { path: '/reading', pageKey: 'reading' },
  '8': { path: '/aesthetic-goods', pageKey: 'aesthetic_goods' },
  '9': { path: '/talent', pageKey: 'talent' },
  '0': { path: '/newsletters', pageKey: 'newsletters' },
  'p': { path: '/podcasts', pageKey: 'podcasts' },
}

function handleKeydown(event) {
  if (event.target.tagName === 'INPUT' || event.target.tagName === 'TEXTAREA') return
  
  if (event.key === '/') {
    event.preventDefault()
    showContact.value = true
    return
  }
  
  if (event.key === 'Escape') {
    if (showContact.value) {
      showContact.value = false
      return
    }
    if (mobileMenuOpen.value) {
      mobileMenuOpen.value = false
      return
    }
  }
  
  // Toggle sidebar with [
  if (event.key === '[') {
    sidebarCollapsed.value = !sidebarCollapsed.value
    localStorage.setItem('sidebarCollapsed', sidebarCollapsed.value)
    return
  }
  
  const mapping = keyMap[event.key]
  if (mapping) {
    // Check if page is enabled (null pageKey means always enabled - home)
    if (mapping.pageKey === null || pagesEnabled.value[mapping.pageKey]) {
      router.push(mapping.path)
    }
  }
}

function handleResize() {
  isMobile.value = window.innerWidth < 1024
}

async function checkAccess() {
  try {
    const response = await checkUserAccess()
    if (response.status === 'success') {
      showSettings.value = response.data.has_access
      isGuest.value = response.data.is_guest
      canEdit.value = response.data.can_edit
      currentUser.value = response.data.user
      currentUserFullName.value = response.data.full_name
      currentUserImage.value = response.data.user_image
    }
  } catch (e) {
    showSettings.value = false
    isGuest.value = true
    canEdit.value = false
    currentUser.value = null
    currentUserFullName.value = null
    currentUserImage.value = null
  }
}

async function handleLogin(userData) {
  isGuest.value = false
  canEdit.value = userData.can_edit
  currentUser.value = userData.user
  showLogin.value = false
  // Refresh access state
  await checkAccess()
}

async function handleLogout() {
  try {
    await apiLogout()
  } catch (e) {
    // Ignore errors
  }
  isGuest.value = true
  canEdit.value = false
  editMode.value = false
  currentUser.value = null
  currentUserFullName.value = null
  currentUserImage.value = null
}

function toggleEditMode() {
  editMode.value = !editMode.value
}

async function loadSettings() {
  try {
    const response = await getHome()
    if (response.status === 'success') {
      pagesEnabled.value = response.data.pages_enabled || {}
      studioEnabled.value = response.data.pages_enabled?.studio || false
      headerLogoLight.value = response.data.header_logo
      headerLogoDark.value = response.data.header_logo_dark
      sidebarLogoLight.value = response.data.sidebar_logo
      sidebarLogoDark.value = response.data.sidebar_logo_dark
      favicon.value = response.data.favicon
      initials.value = response.data.initials || 'CV'
      updateFavicon(response.data.favicon, response.data.initials)
    }
  } catch (e) {
    studioEnabled.value = false
    pagesEnabled.value = {}
  }
}

function updateFavicon(faviconUrl, fallbackInitials) {
  const link = document.querySelector("link[rel~='icon']") || document.createElement('link')
  link.rel = 'icon'
  
  if (faviconUrl) {
    link.href = faviconUrl
  } else {
    const canvas = document.createElement('canvas')
    canvas.width = 32
    canvas.height = 32
    const ctx = canvas.getContext('2d')
    ctx.fillStyle = '#171717'
    ctx.fillRect(0, 0, 32, 32)
    ctx.fillStyle = '#ffffff'
    ctx.font = 'bold 16px sans-serif'
    ctx.textAlign = 'center'
    ctx.textBaseline = 'middle'
    ctx.fillText(fallbackInitials || 'CV', 16, 17)
    link.href = canvas.toDataURL()
  }
  
  document.head.appendChild(link)
}

function toggleSidebar() {
  sidebarCollapsed.value = !sidebarCollapsed.value
  localStorage.setItem('sidebarCollapsed', sidebarCollapsed.value)
}

function closeMobileMenu() {
  mobileMenuOpen.value = false
}

// Close mobile menu on route change
watch(() => route.path, () => {
  mobileMenuOpen.value = false
})

// Guard settings route for guests
router.beforeEach((to, from, next) => {
  if (to.path === '/settings' && isGuest.value) {
    next('/')
  } else {
    next()
  }
})

onMounted(() => {
  initTheme()
  window.addEventListener('keydown', handleKeydown)
  window.addEventListener('resize', handleResize)
  handleResize()
  checkAccess()
  loadSettings()
  
  // Restore sidebar state
  const saved = localStorage.getItem('sidebarCollapsed')
  if (saved !== null) {
    sidebarCollapsed.value = saved === 'true'
  }
})

onUnmounted(() => {
  window.removeEventListener('keydown', handleKeydown)
  window.removeEventListener('resize', handleResize)
})
</script>

<template>
  <div class="min-h-screen" style="background-color: var(--bg-primary); color: var(--text-primary);">
    <!-- Mobile Header -->
    <header 
      class="fixed top-0 left-0 right-0 h-14 flex items-center justify-between px-4 z-30 lg:hidden"
      style="background-color: var(--bg-secondary); border-bottom: 1px solid var(--border-color);"
    >
      <button 
        @click="mobileMenuOpen = true"
        class="p-2 -ml-2 rounded-lg"
        style="color: var(--text-primary);"
      >
        <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
          <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M4 6h16M4 12h16M4 18h16" />
        </svg>
      </button>
      
      <router-link to="/" class="flex items-center">
        <img v-if="headerLogo" :src="headerLogo" alt="Logo" class="h-8 w-auto" />
        <span v-else class="text-lg font-bold" style="font-family: var(--font-heading); color: var(--text-primary);">
          {{ initials }}
        </span>
      </router-link>
      
      <button 
        @click="showContact = true"
        class="p-2 -mr-2 rounded-lg"
        style="color: var(--text-primary);"
      >
        <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
          <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M8 12h.01M12 12h.01M16 12h.01M21 12c0 4.418-4.03 8-9 8a9.863 9.863 0 01-4.255-.949L3 20l1.395-3.72C3.512 15.042 3 13.574 3 12c0-4.418 4.03-8 9-8s9 3.582 9 8z" />
        </svg>
      </button>
    </header>
    
    <NavBar 
      :showSettings="showSettings" 
      :pagesEnabled="pagesEnabled"
      :collapsed="sidebarCollapsed"
      :mobileOpen="mobileMenuOpen"
      :sidebarLogo="sidebarLogo"
      :initials="initials"
      :isGuest="isGuest"
      :canEdit="canEdit"
      :editMode="editMode"
      :userFullName="currentUserFullName"
      :userImage="currentUserImage"
      @openContact="showContact = true" 
      @toggleCollapse="toggleSidebar"
      @closeMobile="closeMobileMenu"
      @openLogin="showLogin = true"
      @logout="handleLogout"
      @toggleEdit="toggleEditMode"
    />
    
    <main 
      class="main-content transition-all duration-300 px-4 sm:px-6 py-6"
      :class="{
        'lg:ml-56': !sidebarCollapsed,
        'lg:ml-16': sidebarCollapsed
      }"
    >
      <div class="max-w-3xl w-full mx-auto">
        <router-view />
      </div>
    </main>
    
    <ThemeToggle class="fixed bottom-4 right-4 z-20" />
    
    <ContactPane v-if="showContact" @close="showContact = false" />
    <LoginPane v-if="showLogin" @close="showLogin = false" @loggedIn="handleLogin" />
  </div>
</template>

<style>
/* Add padding for mobile header */
@media (max-width: 1023px) {
  .main-content {
    padding-top: 4.5rem !important;
  }
}
</style>
