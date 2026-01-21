<script setup>
import { ref, computed } from 'vue'
import { useRoute } from 'vue-router'

const route = useRoute()

const props = defineProps({
  showSettings: { type: Boolean, default: false },
  pagesEnabled: { type: Object, default: () => ({}) },
  collapsed: { type: Boolean, default: false },
  mobileOpen: { type: Boolean, default: false },
  sidebarLogo: { type: String, default: null },
  initials: { type: String, default: 'CV' },
  isGuest: { type: Boolean, default: true },
  canEdit: { type: Boolean, default: false },
  editMode: { type: Boolean, default: false },
  userFullName: { type: String, default: null },
  userImage: { type: String, default: null }
})

const emit = defineEmits(['openContact', 'toggleCollapse', 'closeMobile', 'openLogin', 'logout', 'toggleEdit'])

const userMenuOpen = ref(false)

const userInitials = computed(() => {
  if (!props.userFullName) return '?'
  const parts = props.userFullName.trim().split(' ')
  if (parts.length >= 2) {
    return (parts[0][0] + parts[parts.length - 1][0]).toUpperCase()
  }
  return parts[0][0].toUpperCase()
})

function toggleUserMenu() {
  userMenuOpen.value = !userMenuOpen.value
}

function closeUserMenu() {
  userMenuOpen.value = false
}

const mainNavItems = [
  { path: '/', label: 'Home', key: '1', icon: 'home', pageKey: null },
  { path: '/about', label: 'About', key: '2', icon: 'user', pageKey: 'about' },
  { path: '/projects', label: 'Projects', key: '3', icon: 'folder', pageKey: 'projects' },
  { path: '/writing', label: 'Writing', key: '4', icon: 'edit', pageKey: 'writing' },
  { path: '/investments', label: 'Investments', key: '5', icon: 'trending', pageKey: 'investments' },
  { path: '/studio', label: 'Studio', key: '6', icon: 'palette', pageKey: 'studio' },
]

const resourcesItems = [
  { path: '/reading', label: 'My Reading List', key: '7', icon: 'book', pageKey: 'reading' },
  { path: '/aesthetic-goods', label: 'Stuff I Like', key: '8', icon: 'heart', pageKey: 'aesthetic_goods' },
  { path: '/talent', label: 'Talent', key: '9', icon: 'users', pageKey: 'talent' },
  { path: '/newsletters', label: 'Newsletters', key: '0', icon: 'mail', pageKey: 'newsletters' },
  { path: '/podcasts', label: 'Podcasts', key: 'p', icon: 'mic', pageKey: 'podcasts' },
]

function isPageEnabled(pageKey) {
  if (!pageKey) return true // Home is always enabled
  return props.pagesEnabled[pageKey] !== false && props.pagesEnabled[pageKey] !== 0
}

function isActive(path) {
  if (path === '/') return route.path === '/'
  return route.path.startsWith(path)
}

function handleNavClick() {
  if (props.mobileOpen) {
    emit('closeMobile')
  }
}
</script>

<template>
  <!-- Mobile Overlay -->
  <div 
    v-if="mobileOpen" 
    class="fixed inset-0 bg-black/50 z-40 lg:hidden"
    @click="$emit('closeMobile')"
  ></div>
  
  <nav 
    class="fixed left-0 top-0 h-screen flex flex-col p-4 z-50 transition-all duration-300"
    :class="[
      collapsed ? 'w-16' : 'w-56',
      mobileOpen ? 'translate-x-0' : '-translate-x-full lg:translate-x-0'
    ]"
    style="background-color: var(--bg-secondary); border-right: 1px solid var(--border-color);"
  >
    <!-- Logo & Toggle -->
    <div class="flex items-center justify-between mb-6" :class="collapsed ? 'px-0 justify-center' : 'px-2'">
      <router-link 
        to="/" 
        class="flex items-center"
        @click="handleNavClick"
      >
        <img v-if="sidebarLogo" :src="sidebarLogo" alt="Logo" :class="collapsed ? 'h-6 w-auto' : 'h-8 w-auto'" />
        <span 
          v-else 
          class="text-xl font-bold" 
          style="font-family: var(--font-heading); color: var(--text-primary);"
        >
          {{ collapsed ? initials.charAt(0) : initials }}
        </span>
      </router-link>
      
      <!-- Collapse Toggle (desktop only) -->
      <button 
        v-if="!collapsed"
        @click="$emit('toggleCollapse')"
        class="hidden lg:flex p-1 rounded hover:bg-[var(--bg-tertiary)] transition-colors"
        style="color: var(--text-muted);"
        title="Collapse sidebar"
      >
        <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
          <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M11 19l-7-7 7-7m8 14l-7-7 7-7" />
        </svg>
      </button>
    </div>
    
    <!-- Expand button when collapsed -->
    <button 
      v-if="collapsed"
      @click="$emit('toggleCollapse')"
      class="hidden lg:flex mb-4 p-2 rounded-lg hover:bg-[var(--bg-tertiary)] transition-colors justify-center"
      style="color: var(--text-muted);"
      title="Expand sidebar"
    >
      <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
        <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M13 5l7 7-7 7M5 5l7 7-7 7" />
      </svg>
    </button>
    
    <!-- Main Nav (1-6) -->
    <ul class="space-y-0.5">
      <li v-for="item in mainNavItems" :key="item.path">
        <router-link
          v-if="isPageEnabled(item.pageKey)"
          :to="item.path"
          @click="handleNavClick"
          class="flex items-center gap-2 py-1.5 rounded-lg text-xs transition-colors"
          :class="collapsed ? 'px-0 justify-center' : 'px-2'"
          :style="{
            backgroundColor: isActive(item.path) ? 'var(--bg-tertiary)' : 'transparent',
            color: isActive(item.path) ? 'var(--text-primary)' : 'var(--text-secondary)'
          }"
          :title="collapsed ? item.label : ''"
        >
          <!-- Icons -->
          <svg v-if="item.icon === 'home'" class="w-4 h-4 flex-shrink-0" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M3 12l2-2m0 0l7-7 7 7M5 10v10a1 1 0 001 1h3m10-11l2 2m-2-2v10a1 1 0 01-1 1h-3m-6 0a1 1 0 001-1v-4a1 1 0 011-1h2a1 1 0 011 1v4a1 1 0 001 1m-6 0h6" /></svg>
          <svg v-else-if="item.icon === 'user'" class="w-4 h-4 flex-shrink-0" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M16 7a4 4 0 11-8 0 4 4 0 018 0zM12 14a7 7 0 00-7 7h14a7 7 0 00-7-7z" /></svg>
          <svg v-else-if="item.icon === 'folder'" class="w-4 h-4 flex-shrink-0" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M3 7v10a2 2 0 002 2h14a2 2 0 002-2V9a2 2 0 00-2-2h-6l-2-2H5a2 2 0 00-2 2z" /></svg>
          <svg v-else-if="item.icon === 'edit'" class="w-4 h-4 flex-shrink-0" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M11 5H6a2 2 0 00-2 2v11a2 2 0 002 2h11a2 2 0 002-2v-5m-1.414-9.414a2 2 0 112.828 2.828L11.828 15H9v-2.828l8.586-8.586z" /></svg>
          <svg v-else-if="item.icon === 'trending'" class="w-4 h-4 flex-shrink-0" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M13 7h8m0 0v8m0-8l-8 8-4-4-6 6" /></svg>
          <svg v-else-if="item.icon === 'palette'" class="w-4 h-4 flex-shrink-0" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M7 21a4 4 0 01-4-4V5a2 2 0 012-2h4a2 2 0 012 2v12a4 4 0 01-4 4zm0 0h12a2 2 0 002-2v-4a2 2 0 00-2-2h-2.343M11 7.343l1.657-1.657a2 2 0 012.828 0l2.829 2.829a2 2 0 010 2.828l-8.486 8.485M7 17h.01" /></svg>
          <template v-if="!collapsed">
            <span class="flex-1">{{ item.label }}</span>
            <span class="kbd text-[10px] hidden sm:inline">{{ item.key }}</span>
          </template>
        </router-link>
      </li>
    </ul>
    
    <!-- Resources Section -->
    <div class="mt-4">
      <h3 
        v-if="!collapsed" 
        class="px-2 mb-1 text-[10px] font-medium uppercase tracking-wider" 
        style="color: var(--text-muted);"
      >
        Resources
      </h3>
      <div v-else class="border-t mb-2" style="border-color: var(--border-color);"></div>
      <ul class="space-y-0.5">
        <li v-for="item in resourcesItems" :key="item.path">
          <router-link
            v-if="isPageEnabled(item.pageKey)"
            :to="item.path"
            @click="handleNavClick"
            class="flex items-center gap-2 py-1.5 rounded-lg text-xs transition-colors"
            :class="collapsed ? 'px-0 justify-center' : 'px-2'"
            :style="{
              backgroundColor: isActive(item.path) ? 'var(--bg-tertiary)' : 'transparent',
              color: isActive(item.path) ? 'var(--text-primary)' : 'var(--text-secondary)'
            }"
            :title="collapsed ? item.label : ''"
          >
            <svg v-if="item.icon === 'book'" class="w-4 h-4 flex-shrink-0" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 6.253v13m0-13C10.832 5.477 9.246 5 7.5 5S4.168 5.477 3 6.253v13C4.168 18.477 5.754 18 7.5 18s3.332.477 4.5 1.253m0-13C13.168 5.477 14.754 5 16.5 5c1.747 0 3.332.477 4.5 1.253v13C19.832 18.477 18.247 18 16.5 18c-1.746 0-3.332.477-4.5 1.253" /></svg>
            <svg v-else-if="item.icon === 'heart'" class="w-4 h-4 flex-shrink-0" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M4.318 6.318a4.5 4.5 0 000 6.364L12 20.364l7.682-7.682a4.5 4.5 0 00-6.364-6.364L12 7.636l-1.318-1.318a4.5 4.5 0 00-6.364 0z" /></svg>
            <svg v-else-if="item.icon === 'users'" class="w-4 h-4 flex-shrink-0" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 4.354a4 4 0 110 5.292M15 21H3v-1a6 6 0 0112 0v1zm0 0h6v-1a6 6 0 00-9-5.197M13 7a4 4 0 11-8 0 4 4 0 018 0z" /></svg>
            <svg v-else-if="item.icon === 'mail'" class="w-4 h-4 flex-shrink-0" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M3 8l7.89 5.26a2 2 0 002.22 0L21 8M5 19h14a2 2 0 002-2V7a2 2 0 00-2-2H5a2 2 0 00-2 2v10a2 2 0 002 2z" /></svg>
            <svg v-else-if="item.icon === 'mic'" class="w-4 h-4 flex-shrink-0" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M19 11a7 7 0 01-7 7m0 0a7 7 0 01-7-7m7 7v4m0 0H8m4 0h4m-4-8a3 3 0 01-3-3V5a3 3 0 116 0v6a3 3 0 01-3 3z" /></svg>
            <template v-if="!collapsed">
              <span class="flex-1">{{ item.label }}</span>
              <span class="kbd text-[10px] hidden sm:inline">{{ item.key }}</span>
            </template>
          </router-link>
        </li>
      </ul>
    </div>
    
    <!-- Stay in Touch Section -->
    <div class="mt-4">
      <h3 
        v-if="!collapsed" 
        class="px-2 mb-1 text-[10px] font-medium uppercase tracking-wider" 
        style="color: var(--text-muted);"
      >
        Stay in Touch
      </h3>
      <div v-else class="border-t mb-2" style="border-color: var(--border-color);"></div>
      <button
        @click="$emit('openContact'); handleNavClick()"
        class="w-full flex items-center gap-2 py-1.5 rounded-lg text-xs transition-colors text-left"
        :class="collapsed ? 'px-0 justify-center' : 'px-2'"
        style="color: var(--text-secondary);"
        :title="collapsed ? 'Contact' : ''"
      >
        <svg class="w-4 h-4 flex-shrink-0" fill="none" stroke="currentColor" viewBox="0 0 24 24">
          <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M8 12h.01M12 12h.01M16 12h.01M21 12c0 4.418-4.03 8-9 8a9.863 9.863 0 01-4.255-.949L3 20l1.395-3.72C3.512 15.042 3 13.574 3 12c0-4.418 4.03-8 9-8s9 3.582 9 8z" />
        </svg>
        <template v-if="!collapsed">
          <span class="flex-1">Contact</span>
          <span class="kbd text-[10px] hidden sm:inline">/</span>
        </template>
      </button>
    </div>
    
    <!-- Bottom Actions -->
    <div class="mt-auto pt-3 border-t" style="border-color: var(--border-color);">
      <!-- Login Button (for guests) -->
      <button
        v-if="isGuest"
        @click="$emit('openLogin'); handleNavClick()"
        class="w-full flex items-center gap-2 py-2 rounded-lg text-xs transition-colors"
        :class="collapsed ? 'px-0 justify-center' : 'px-2'"
        style="color: var(--text-secondary);"
        :title="collapsed ? 'Login' : ''"
      >
        <svg class="w-4 h-4 flex-shrink-0" fill="none" stroke="currentColor" viewBox="0 0 24 24">
          <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M11 16l-4-4m0 0l4-4m-4 4h14m-5 4v1a3 3 0 01-3 3H6a3 3 0 01-3-3V7a3 3 0 013-3h7a3 3 0 013 3v1" />
        </svg>
        <span v-if="!collapsed">Login</span>
      </button>
      
      <!-- User Menu (for authenticated users) -->
      <div v-else class="relative">
        <!-- User Button -->
        <button
          @click="toggleUserMenu"
          class="w-full flex items-center gap-2 py-2 rounded-lg text-xs transition-colors hover:bg-[var(--bg-tertiary)]"
          :class="collapsed ? 'px-0 justify-center' : 'px-2'"
          style="color: var(--text-primary);"
          :title="collapsed ? userFullName : ''"
        >
          <!-- Avatar -->
          <div class="w-6 h-6 rounded-full overflow-hidden flex-shrink-0 flex items-center justify-center" style="background-color: var(--bg-tertiary);">
            <img v-if="userImage" :src="userImage" alt="Avatar" class="w-full h-full object-cover" />
            <span v-else class="text-[10px] font-medium" style="color: var(--text-secondary);">{{ userInitials }}</span>
          </div>
          <template v-if="!collapsed">
            <span class="flex-1 text-left truncate">{{ userFullName }}</span>
            <svg class="w-3 h-3 flex-shrink-0 transition-transform" :class="{ 'rotate-180': userMenuOpen }" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M19 9l-7 7-7-7" />
            </svg>
          </template>
        </button>
        
        <!-- Dropdown Menu -->
        <div 
          v-if="userMenuOpen"
          class="absolute bottom-full left-0 right-0 mb-1 py-1 rounded-lg shadow-lg"
          style="background-color: var(--bg-elevated); border: 1px solid var(--border-color);"
          :class="collapsed ? 'left-0 w-40' : ''"
        >
          <!-- Settings -->
          <router-link
            v-if="showSettings"
            to="/settings"
            @click="closeUserMenu(); handleNavClick()"
            class="flex items-center gap-2 px-3 py-2 text-xs transition-colors hover:bg-[var(--bg-tertiary)]"
            style="color: var(--text-secondary);"
          >
            <svg class="w-4 h-4 flex-shrink-0" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M10.325 4.317c.426-1.756 2.924-1.756 3.35 0a1.724 1.724 0 002.573 1.066c1.543-.94 3.31.826 2.37 2.37a1.724 1.724 0 001.065 2.572c1.756.426 1.756 2.924 0 3.35a1.724 1.724 0 00-1.066 2.573c.94 1.543-.826 3.31-2.37 2.37a1.724 1.724 0 00-2.572 1.065c-.426 1.756-2.924 1.756-3.35 0a1.724 1.724 0 00-2.573-1.066c-1.543.94-3.31-.826-2.37-2.37a1.724 1.724 0 00-1.065-2.572c-1.756-.426-1.756-2.924 0-3.35a1.724 1.724 0 001.066-2.573c-.94-1.543.826-3.31 2.37-2.37.996.608 2.296.07 2.572-1.065z" />
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M15 12a3 3 0 11-6 0 3 3 0 016 0z" />
            </svg>
            <span>Settings</span>
          </router-link>
          
          <!-- Edit Content -->
          <button
            v-if="canEdit"
            @click="$emit('toggleEdit'); closeUserMenu(); handleNavClick()"
            class="w-full flex items-center gap-2 px-3 py-2 text-xs transition-colors hover:bg-[var(--bg-tertiary)] text-left"
            :style="{ color: editMode ? 'var(--text-primary)' : 'var(--text-secondary)' }"
          >
            <svg class="w-4 h-4 flex-shrink-0" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M11 5H6a2 2 0 00-2 2v11a2 2 0 002 2h11a2 2 0 002-2v-5m-1.414-9.414a2 2 0 112.828 2.828L11.828 15H9v-2.828l8.586-8.586z" />
            </svg>
            <span>{{ editMode ? 'Exit Edit Mode' : 'Edit Content' }}</span>
          </button>
          
          <!-- Switch to Desk -->
          <a
            href="/app"
            @click="closeUserMenu()"
            class="flex items-center gap-2 px-3 py-2 text-xs transition-colors hover:bg-[var(--bg-tertiary)]"
            style="color: var(--text-secondary);"
          >
            <svg class="w-4 h-4 flex-shrink-0" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 17V7m0 10a2 2 0 01-2 2H5a2 2 0 01-2-2V7a2 2 0 012-2h2a2 2 0 012 2m0 10a2 2 0 002 2h2a2 2 0 002-2M9 7a2 2 0 012-2h2a2 2 0 012 2m0 10V7m0 10a2 2 0 002 2h2a2 2 0 002-2V7a2 2 0 00-2-2h-2a2 2 0 00-2 2" />
            </svg>
            <span>Switch to Desk</span>
          </a>
          
          <!-- Divider -->
          <div class="my-1 border-t" style="border-color: var(--border-color);"></div>
          
          <!-- Logout -->
          <button
            @click="$emit('logout'); closeUserMenu(); handleNavClick()"
            class="w-full flex items-center gap-2 px-3 py-2 text-xs transition-colors hover:bg-[var(--bg-tertiary)] text-left"
            style="color: var(--text-secondary);"
          >
            <svg class="w-4 h-4 flex-shrink-0" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M17 16l4-4m0 0l-4-4m4 4H7m6 4v1a3 3 0 01-3 3H6a3 3 0 01-3-3V7a3 3 0 013-3h4a3 3 0 013 3v1" />
            </svg>
            <span>Logout</span>
          </button>
        </div>
      </div>
    </div>
  </nav>
</template>
