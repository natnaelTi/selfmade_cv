import { ref, computed } from 'vue'

const THEME_KEY = 'selfmade-cv-theme'

export const theme = ref(localStorage.getItem(THEME_KEY) || 'auto')

export const isDarkMode = ref(false)

function updateIsDarkMode() {
  if (theme.value === 'dark') {
    isDarkMode.value = true
  } else if (theme.value === 'light') {
    isDarkMode.value = false
  } else {
    isDarkMode.value = window.matchMedia('(prefers-color-scheme: dark)').matches
  }
}

export function setTheme(newTheme) {
  theme.value = newTheme
  localStorage.setItem(THEME_KEY, newTheme)
  applyTheme()
}

export function applyTheme() {
  const root = document.documentElement
  
  if (theme.value === 'dark') {
    root.classList.add('dark')
  } else if (theme.value === 'light') {
    root.classList.remove('dark')
  } else {
    if (window.matchMedia('(prefers-color-scheme: dark)').matches) {
      root.classList.add('dark')
    } else {
      root.classList.remove('dark')
    }
  }
  
  updateIsDarkMode()
}

export function initTheme() {
  applyTheme()
  
  window.matchMedia('(prefers-color-scheme: dark)').addEventListener('change', () => {
    if (theme.value === 'auto') {
      applyTheme()
    }
  })
}
