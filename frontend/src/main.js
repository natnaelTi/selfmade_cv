import { createApp } from 'vue'
import { createRouter, createWebHistory } from 'vue-router'
import App from './App.vue'
import './index.css'

import HomePage from './pages/HomePage.vue'
import AboutPage from './pages/AboutPage.vue'
import ProjectsPage from './pages/ProjectsPage.vue'
import ProjectDetailPage from './pages/ProjectDetailPage.vue'
import WritingPage from './pages/WritingPage.vue'
import PostDetailPage from './pages/PostDetailPage.vue'
import InvestmentsPage from './pages/InvestmentsPage.vue'
import StudioPage from './pages/StudioPage.vue'
import ReadingListPage from './pages/ReadingListPage.vue'
import AestheticGoodsPage from './pages/AestheticGoodsPage.vue'
import TalentPage from './pages/TalentPage.vue'
import NewslettersPage from './pages/NewslettersPage.vue'
import PodcastsPage from './pages/PodcastsPage.vue'
import SettingsPage from './pages/SettingsPage.vue'

const routes = [
  { path: '/', component: HomePage, meta: { key: '1' } },
  { path: '/about', component: AboutPage, meta: { key: '2' } },
  { path: '/projects', component: ProjectsPage, meta: { key: '3' } },
  { path: '/projects/:slug', component: ProjectDetailPage },
  { path: '/writing', component: WritingPage, meta: { key: '4' } },
  { path: '/writing/:slug', component: PostDetailPage },
  { path: '/investments', component: InvestmentsPage, meta: { key: '5' } },
  { path: '/studio', component: StudioPage, meta: { key: '6' } },
  { path: '/reading', component: ReadingListPage, meta: { key: '7' } },
  { path: '/aesthetic-goods', component: AestheticGoodsPage, meta: { key: '8' } },
  { path: '/talent', component: TalentPage, meta: { key: '9' } },
  { path: '/newsletters', component: NewslettersPage },
  { path: '/podcasts', component: PodcastsPage },
  { path: '/settings', component: SettingsPage },
]

// Get base path from server (set in index.html or cv.html template)
const basePath = window.cv_base_path || '/'

const router = createRouter({
  history: createWebHistory(basePath),
  routes,
})

const app = createApp(App)
app.use(router)
app.mount('#app')
