# Selfmade CV - Developer Documentation

Comprehensive technical documentation for the Selfmade CV Frappe application.

---

## Table of Contents

1. [Architecture Overview](#architecture-overview)
2. [Installation](#installation)
3. [Directory Structure](#directory-structure)
4. [DocTypes Reference](#doctypes-reference)
5. [API Reference](#api-reference)
6. [Frontend Architecture](#frontend-architecture)
7. [Theming System](#theming-system)
8. [Customization Guide](#customization-guide)
9. [Development Workflow](#development-workflow)
10. [Deployment](#deployment)

---

## Architecture Overview

Selfmade CV is a Frappe application with a decoupled Vue 3 SPA frontend.

```
┌─────────────────────────────────────────────────────────────────┐
│                        Browser                                   │
│  ┌────────────────────────────────────────────────────────────┐ │
│  │                    Vue 3 SPA (Vite)                        │ │
│  │  - Vue Router for navigation                               │ │
│  │  - Composition API                                         │ │
│  │  - Tailwind CSS + CSS Variables                           │ │
│  └────────────────────────────────────────────────────────────┘ │
└─────────────────────────────────────────────────────────────────┘
                              │
                              │ REST API (/api/method/selfmade_cv.api.*)
                              ▼
┌─────────────────────────────────────────────────────────────────┐
│                     Frappe Backend                               │
│  ┌────────────────────────────────────────────────────────────┐ │
│  │                    api.py                                   │ │
│  │  - @frappe.whitelist(allow_guest=True) for public          │ │
│  │  - @frappe.whitelist() for authenticated                   │ │
│  └────────────────────────────────────────────────────────────┘ │
│  ┌────────────────────────────────────────────────────────────┐ │
│  │                   DocTypes                                  │ │
│  │  - CV Site Settings (Single)                               │ │
│  │  - CV Project, Blog Post, Career Experience, etc.          │ │
│  └────────────────────────────────────────────────────────────┘ │
│  ┌────────────────────────────────────────────────────────────┐ │
│  │                   MariaDB                                   │ │
│  └────────────────────────────────────────────────────────────┘ │
└─────────────────────────────────────────────────────────────────┘
```

### Key Technologies

| Layer | Technology |
|-------|------------|
| Frontend | Vue 3, Vite, Tailwind CSS |
| Backend | Python 3, Frappe Framework |
| Database | MariaDB |
| Routing | Vue Router + Frappe website_route_rules |

---

## Installation

### Prerequisites

- Frappe Bench (v15+)
- Node.js 18+
- Yarn

### Install App

```bash
# Get the app
bench get-app selfmade_cv https://your-repo-url.git

# Install on site
bench --site your-site.local install-app selfmade_cv

# Build frontend
cd apps/selfmade_cv/frontend
yarn install
yarn build

# Copy assets
cp -r apps/selfmade_cv/selfmade_cv/public/* sites/assets/selfmade_cv/

# Migrate
bench --site your-site.local migrate
```

### Seed Sample Data

```bash
bench --site your-site.local console
>>> from selfmade_cv.install import seed_sample_data
>>> seed_sample_data()
```

---

## Directory Structure

```
apps/selfmade_cv/
├── frontend/                          # Vue 3 SPA
│   ├── src/
│   │   ├── components/                # Reusable Vue components
│   │   │   ├── NavBar.vue             # Sidebar navigation
│   │   │   ├── ContactPane.vue        # Contact modal
│   │   │   ├── ThemeToggle.vue        # Light/dark/auto toggle
│   │   │   ├── CareerPopup.vue        # Career detail modal
│   │   │   ├── EditableText.vue       # Inline editing
│   │   │   ├── EditableUpdateCard.vue # Editable update card
│   │   │   └── ...
│   │   ├── pages/                     # Route pages
│   │   │   ├── HomePage.vue
│   │   │   ├── AboutPage.vue
│   │   │   ├── ProjectsPage.vue
│   │   │   ├── SettingsPage.vue
│   │   │   └── ...
│   │   ├── data/
│   │   │   └── api.js                 # Frappe API wrapper
│   │   ├── utils/
│   │   │   ├── greetings.js           # Localized greetings
│   │   │   └── theme.js               # Theme management
│   │   ├── App.vue                    # Root component
│   │   ├── main.js                    # Vue app entry
│   │   └── index.css                  # Global styles + CSS vars
│   ├── vite.config.js
│   ├── tailwind.config.js
│   └── package.json
│
├── selfmade_cv/                       # Python module
│   ├── api.py                         # Whitelisted API endpoints
│   ├── hooks.py                       # Frappe hooks
│   ├── install.py                     # Installation/seeding
│   ├── events.py                      # Doc event handlers
│   ├── overrides.py                   # Home page override
│   ├── www/
│   │   ├── index.html                 # SPA entry (root path)
│   │   ├── index.py                   # Context for index
│   │   ├── cv.html                    # SPA entry (legacy /cv path)
│   │   └── cv.py                      # Context for cv
│   ├── public/frontend/               # Built frontend assets
│   ├── selfmade_cv/doctype/           # All DocTypes
│   │   ├── cv_site_settings/
│   │   ├── cv_project/
│   │   ├── blog_post/
│   │   ├── career_experience/
│   │   └── ...
│   └── workspace/                     # Frappe Desk workspace
│
├── CONTEXT.md                         # Quick reference
├── build.sh                           # Build script
└── pyproject.toml
```

---

## DocTypes Reference

### Single DocTypes

#### CV Site Settings

Main configuration for the site. Single DocType.

| Field | Type | Description |
|-------|------|-------------|
| `site_path` | Data | URL path (empty for root) |
| `favicon` | Attach Image | Browser favicon |
| `header_logo` | Attach Image | Mobile header logo |
| `header_logo_dark` | Attach Image | Dark mode header logo |
| `sidebar_logo` | Attach Image | Sidebar logo |
| `sidebar_logo_dark` | Attach Image | Dark mode sidebar logo |
| `profile_picture` | Attach Image | Profile photo |
| `profile_picture_dark` | Attach Image | Dark mode profile photo |
| `owner_name` | Data | Full name (required) |
| `slogan` | Data | Tagline |
| `email` | Data | Contact email |
| `calendly_url` | Data | Scheduling URL |
| `social_links` | Table (CV Social Link) | Social profiles |
| `about_enabled` | Check | Show About page |
| `projects_enabled` | Check | Show Projects page |
| `writing_enabled` | Check | Show Writing page |
| `investments_enabled` | Check | Show Investments page |
| `studio_enabled` | Check | Show Studio page |
| `reading_enabled` | Check | Show Reading page |
| `aesthetic_goods_enabled` | Check | Show Aesthetic Goods page |
| `talent_enabled` | Check | Show Talent page |
| `newsletters_enabled` | Check | Show Newsletters page |
| `podcasts_enabled` | Check | Show Podcasts page |
| `about_intro` | Text Editor | About page intro |
| `projects_intro` | Text Editor | Projects page intro |
| `homepage_tip` | Data | Navigation tip text |
| `homepage_sections` | Table (CV Homepage Section) | Homepage grid |
| `studio_artist` | Link (Artist) | Selected artist |
| `studio_intro` | Text Editor | Studio intro |
| `studio_bio` | Text Editor | Artist bio |
| `studio_url` | Data | Studio website |
| `featured_post` | Link (Blog Post) | Featured blog post |
| `linkedin_embed_codes` | Text | LinkedIn embeds |
| `instagram_embed_codes` | Text | Instagram embeds |
| `update_order` | Table (CV Update) | Updates list |

### Regular DocTypes

#### CV Project

| Field | Type | Description |
|-------|------|-------------|
| `title` | Data | Project title (required) |
| `slug` | Data | URL slug (required, unique) |
| `date` | Date | Project date |
| `category` | Link (CV Project Category) | Project category |
| `cover_image` | Attach Image | Cover image |
| `link` | Data (URL) | Project link |
| `description` | Text Editor | Full description |
| `tags` | Table (CV Project Tag) | Project tags |

**Naming Rule**: `field:slug`

#### Blog Post

| Field | Type | Description |
|-------|------|-------------|
| `title` | Data | Post title (required) |
| `slug` | Data | URL slug (required, unique) |
| `category` | Link (Blog Post Category) | Post category |
| `publish_date` | Date | Publication date |
| `thumbnail` | Attach Image | Post thumbnail |
| `summary` | Small Text | Post summary |
| `content` | Text Editor | Full content |

**Naming Rule**: `field:slug`

#### Career Experience

| Field | Type | Description |
|-------|------|-------------|
| `company` | Data | Company name (required) |
| `role` | Data | Job title (required) |
| `company_logo` | Attach Image | Company logo |
| `start_date` | Date | Start date (required) |
| `end_date` | Date | End date |
| `is_current` | Check | Current position |
| `location` | Data | Location |
| `summary` | Text Editor | Role summary (required) |
| `responsibilities` | Text Editor | Responsibilities |
| `achievements` | Text Editor | Achievements |
| `contributions` | Text Editor | Contributions |
| `company_url` | Data (URL) | Company website |
| `linkedin_url` | Data (URL) | LinkedIn URL |
| `reference_name` | Data | Reference name |
| `reference_title` | Data | Reference title |
| `reference_email` | Data (Email) | Reference email |
| `reference_phone` | Data (Phone) | Reference phone |
| `reference_linkedin` | Data (URL) | Reference LinkedIn |

**Naming Rule**: `format:{company}-{role}`

#### Education Entry

| Field | Type | Description |
|-------|------|-------------|
| `institution` | Data | School name (required) |
| `degree` | Data | Degree/cert (required) |
| `field_of_study` | Data | Major/field |
| `institution_logo` | Attach Image | Institution logo |
| `start_date` | Date | Start date (required) |
| `end_date` | Date | End date |
| `is_current` | Check | Currently studying |
| `location` | Data | Location |
| `description` | Text Editor | Description |
| `grade` | Data | Grade/GPA |
| `activities` | Text | Activities |
| `institution_url` | Data (URL) | Institution website |
| `certificate_url` | Data (URL) | Certificate link |

#### Investment

| Field | Type | Description |
|-------|------|-------------|
| `title` | Data | Investment name (required) |
| `type` | Select | Private/Public (required) |
| `investment_date` | Date | Investment date |
| `logo` | Attach Image | Company logo |
| `website` | Data (URL) | Website |
| `is_active` | Check | Still active |
| `exit_date` | Date | Exit date |
| `description` | Text | Description |

#### Other DocTypes

- **Reading List Entry**: title, author, url, category, notes, image, tags[]
- **Aesthetic Good**: title, category, brand, description, image
- **Talent Entry**: talent_name, role, website, notable_work, image, tags[]
- **Newsletter Entry**: newsletter_name, url, description, logo, category
- **Podcast Entry**: podcast_name, url, description, logo, category
- **Boutique Item**: title, sku, description, image, download_link

### Child Tables

| DocType | Parent | Fields |
|---------|--------|--------|
| CV Update | CV Site Settings | title, content, date, icon, url, is_external |
| CV Homepage Section | CV Site Settings | section_column, section_row, content_text, link_text, link_url, is_external_link |
| CV Social Link | CV Site Settings | platform, url |
| CV Project Tag | CV Project | tag_name |
| Reading Tag | Reading List Entry | tag |
| Talent Tag | Talent Entry | tag |

---

## API Reference

All endpoints at `/api/method/selfmade_cv.api.<endpoint>`.

### Public Endpoints (Guest Accessible)

| Endpoint | Method | Description |
|----------|--------|-------------|
| `get_home` | GET | Homepage data (profile, sections, updates) |
| `get_about` | GET | About page data (profile, embeds) |
| `get_all_updates` | GET | All updates |
| `get_career` | GET | Career experiences |
| `get_education` | GET | Education entries |
| `get_projects` | GET | All projects with tags |
| `get_project(slug)` | GET | Single project by slug |
| `get_posts(category?)` | GET | Blog posts, optional filter |
| `get_post(slug)` | GET | Single post by slug |
| `get_investments` | GET | Investments grouped by type |
| `get_studio` | GET | Studio data (artworks, exhibitions) |
| `get_reading_list(category?, recent_only?)` | GET | Reading entries |
| `get_aesthetic_goods(category?)` | GET | Aesthetic goods |
| `get_talent(role?)` | GET | Talent entries |
| `get_newsletters(category?)` | GET | Newsletters |
| `get_podcasts(category?)` | GET | Podcasts |
| `get_blog_categories` | GET | Blog categories |
| `get_reading_list_categories` | GET | Reading categories |
| `get_talent_roles` | GET | Talent roles |
| `check_user_access` | GET | User access info |
| `get_visitor_location` | GET | Visitor country (IP-based) |
| `get_page_intros` | GET | All page introductions |
| `login(usr, pwd)` | POST | Authenticate user |

### Authenticated Endpoints

| Endpoint | Method | Description |
|----------|--------|-------------|
| `logout` | POST | Logout user |
| `purge_sample_data` | POST | Remove sample data |
| `regenerate_sample_data` | POST | Re-seed sample data |
| `get_cv_site_settings` | GET | Full settings (CV Editor) |
| `save_site_settings(field, value)` | POST | Save single field |
| `save_update(idx, ...)` | POST | Update an update entry |
| `add_update(...)` | POST | Add new update |
| `delete_update(idx)` | POST | Delete update |
| `save_career(name, ...)` | POST | Save career |
| `add_career(...)` | POST | Add career |
| `delete_career(name)` | POST | Delete career |
| `save_project(name, ...)` | POST | Save project |
| `add_project(...)` | POST | Add project |
| `delete_project(name)` | POST | Delete project |
| `save_blog_post(name, ...)` | POST | Save blog post |
| `add_blog_post(...)` | POST | Add blog post |
| `delete_blog_post(name)` | POST | Delete blog post |
| `save_investment(name, ...)` | POST | Save investment |
| `add_investment(...)` | POST | Add investment |
| `delete_investment(name)` | POST | Delete investment |
| ... | ... | Similar CRUD for all DocTypes |

### Response Format

All endpoints return:

```json
{
  "status": "success",
  "data": { ... }
}
```

Or on error:

```json
{
  "status": "error",
  "message": "Error description"
}
```

### API Client (api.js)

```javascript
const BASE_URL = '/api/method/selfmade_cv.api'

async function fetchAPI(endpoint, params = {}) {
  const url = new URL(`${BASE_URL}.${endpoint}`, window.location.origin)
  Object.entries(params).forEach(([key, value]) => {
    if (value !== undefined && value !== null) {
      url.searchParams.append(key, value)
    }
  })
  const response = await fetch(url.toString())
  const data = await response.json()
  return data.message || data
}

async function postAPI(endpoint, data = {}) {
  const response = await fetch(`${BASE_URL}.${endpoint}`, {
    method: 'POST',
    headers: {
      'Content-Type': 'application/json',
      'X-Frappe-CSRF-Token': window.csrf_token || '',
    },
    body: JSON.stringify(data),
  })
  const result = await response.json()
  return result.message || result
}

// Exports: getHome, getAbout, getProjects, getPosts, etc.
```

---

## Frontend Architecture

### Vue 3 Composition API

All components use `<script setup>` with Composition API:

```vue
<script setup>
import { ref, onMounted, computed, inject } from 'vue'
import { getHome } from '@/data/api'

const editMode = inject('editMode', ref(false))
const data = ref(null)
const loading = ref(true)

onMounted(async () => {
  const response = await getHome()
  if (response.status === 'success') {
    data.value = response.data
  }
  loading.value = false
})
</script>
```

### Routing (main.js)

```javascript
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
```

### State Management

No external state library. Uses:
- `ref()` and `reactive()` for local state
- `provide()` / `inject()` for cross-component state
- `localStorage` for persistence

```javascript
// App.vue provides edit mode
provide('editMode', editMode)
provide('canEdit', canEdit)

// Child components inject
const editMode = inject('editMode', ref(false))
```

### Edit Mode System

1. App.vue provides `editMode` and `canEdit`
2. Components inject and conditionally render editable UI
3. Editable components call API on change

```vue
<template>
  <template v-if="editMode">
    <EditableUpdateCard ... @updated="..." @deleted="..." />
  </template>
  <template v-else>
    <UpdateCard ... />
  </template>
</template>
```

---

## Theming System

### CSS Variables

Defined in `index.css`:

```css
:root {
  --font-heading: 'Montserrat', system-ui, sans-serif;
  --font-body: 'Gotham', 'Montserrat', system-ui, sans-serif;
  --bg-primary: #ffffff;
  --bg-secondary: #fafafa;
  --bg-tertiary: #f5f5f5;
  --bg-elevated: #ffffff;
  --text-primary: #171717;
  --text-secondary: #525252;
  --text-muted: #737373;
  --border-color: #e5e5e5;
  --border-subtle: #f5f5f5;
  --accent: #171717;
  --accent-text: #ffffff;
}

.dark {
  --bg-primary: #0a0a0a;
  --bg-secondary: #171717;
  --bg-tertiary: #262626;
  --bg-elevated: #1f1f1f;
  --text-primary: #fafafa;
  --text-secondary: #a3a3a3;
  --text-muted: #737373;
  --border-color: #404040;
  --border-subtle: #262626;
  --accent: #fafafa;
  --accent-text: #171717;
}
```

### Theme Manager (theme.js)

```javascript
import { ref } from 'vue'

const THEME_KEY = 'selfmade-cv-theme'
export const theme = ref(localStorage.getItem(THEME_KEY) || 'auto')
export const isDarkMode = ref(false)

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
    // Auto: follow system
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
  window.matchMedia('(prefers-color-scheme: dark)')
    .addEventListener('change', () => {
      if (theme.value === 'auto') applyTheme()
    })
}
```

### Dark Mode Images

Components check `isDarkMode` for alternate images:

```javascript
const profilePicture = computed(() => {
  if (isDarkMode.value && data.value.profile_picture_dark) {
    return data.value.profile_picture_dark
  }
  return data.value.profile_picture
})
```

---

## Customization Guide

### Adding a New Page

1. **Create DocType** (if new data type needed):
   ```
   selfmade_cv/selfmade_cv/doctype/my_new_type/
   ├── my_new_type.json
   └── my_new_type.py
   ```

2. **Add API Endpoints** in `api.py`:
   ```python
   @frappe.whitelist(allow_guest=True)
   def get_my_data():
       data = frappe.get_all("My New Type", fields=["*"])
       return {"status": "success", "data": data}
   ```

3. **Create Vue Page** in `frontend/src/pages/MyPage.vue`

4. **Add Route** in `main.js`:
   ```javascript
   { path: '/my-page', component: MyPage, meta: { key: 'x' } }
   ```

5. **Add to Navigation** in `NavBar.vue`

6. **Add Hook Route** in `hooks.py`:
   ```python
   {"from_route": "/my-page", "to_route": "index"},
   ```

7. **Add Visibility Toggle** in CV Site Settings

### Adding a New Field to Settings

1. Update `cv_site_settings.json`:
   ```json
   {"fieldname": "my_field", "fieldtype": "Data", "label": "My Field"}
   ```

2. Run `bench --site <site> migrate`

3. Update `get_cv_site_settings()` in `api.py`

4. Add UI in `SettingsPage.vue`

### Custom Greetings

Edit `frontend/src/utils/greetings.js`:

```javascript
const greetingsByCountry = {
  XX: {  // Country code
    morning: { local: "Local Morning", english: "Good Morning" },
    midday: { local: "Local Hello", english: "Hello" },
    afternoon: { local: "Local Afternoon", english: "Good Afternoon" },
    evening: { local: "Local Evening", english: "Good Evening" },
  },
  // ...
}
```

### Custom Styles

Override in `index.css`:

```css
/* Custom colors */
:root {
  --accent: #your-color;
}

/* Custom components */
.my-component {
  background-color: var(--bg-secondary);
}
```

---

## Development Workflow

### Frontend Development

```bash
cd apps/selfmade_cv/frontend

# Install dependencies
yarn install

# Start dev server (port 8080)
yarn dev

# Access at http://<site>:8080/
```

### Backend Development

```bash
# Start bench
bench start

# Access at http://<site>:8000/

# Python console
bench --site <site> console
```

### Building for Production

```bash
cd apps/selfmade_cv/frontend
yarn build

# Assets output to ../selfmade_cv/public/frontend/

# Copy to sites
cp -r ../selfmade_cv/public/* ../../sites/assets/selfmade_cv/
```

### Testing

```bash
# Enable tests
bench --site <site> set-config allow_tests true

# Run tests
bench --site <site> run-tests --app selfmade_cv
```

### Linting

```bash
# Python
ruff check --fix apps/selfmade_cv
ruff format apps/selfmade_cv

# JavaScript
cd apps/selfmade_cv/frontend
npx eslint src/
npx prettier --write src/
```

---

## Deployment

### Production Build

```bash
# Build frontend
cd apps/selfmade_cv/frontend
NODE_ENV=production yarn build

# Copy assets
cp -r ../selfmade_cv/public/* ../../sites/assets/selfmade_cv/

# Clear cache
bench --site <site> clear-cache

# Restart
sudo supervisorctl restart all
```

### Nginx Configuration

Frappe handles routing via `website_route_rules`. Ensure Nginx proxies to Frappe correctly.

### Environment Variables

No special environment variables required. Configuration is in:
- `sites/common_site_config.json`
- `sites/<site>/site_config.json`

### Hooks Configuration

```python
# hooks.py
website_route_rules = [
    {"from_route": "/about", "to_route": "index"},
    {"from_route": "/projects", "to_route": "index"},
    {"from_route": "/projects/<path:app_path>", "to_route": "index"},
    # ... all SPA routes
    {"from_route": "/cv", "to_route": "cv"},
    {"from_route": "/cv/<path:app_path>", "to_route": "cv"},
]

home_page = "index"
get_website_user_home_page = "selfmade_cv.overrides.get_home_page"
after_install = "selfmade_cv.install.after_install"
```

---

## Security

### Role-Based Access

| Role | Capabilities |
|------|--------------|
| Guest | View public content |
| CV Editor | CRUD all content via API |
| Website Manager | Full DocType access |
| System Manager | Full system access |

### Permission Checking

```python
def check_cv_editor_permission():
    if frappe.session.user == "Guest":
        frappe.throw(_("Not permitted"), frappe.PermissionError)
    user_roles = frappe.get_roles(frappe.session.user)
    if "Administrator" not in user_roles and "CV Editor" not in user_roles:
        frappe.throw(_("Not permitted"), frappe.PermissionError)
```

### CSRF Protection

```javascript
async function postAPI(endpoint, data = {}) {
  const response = await fetch(`${BASE_URL}.${endpoint}`, {
    method: 'POST',
    headers: {
      'Content-Type': 'application/json',
      'X-Frappe-CSRF-Token': window.csrf_token || '',
    },
    body: JSON.stringify(data),
  })
  // ...
}
```

Token injected via `index.html`/`cv.html`:
```html
<script>
  window.csrf_token = "{{ csrf_token }}"
</script>
```

---

## Troubleshooting

### Common Issues

**Frontend not loading**
- Check `yarn build` completed
- Verify assets copied to `sites/assets/selfmade_cv/`
- Clear browser cache

**API 403/401 errors**
- Check CSRF token is being sent
- Verify user role permissions
- Check `allow_guest=True` on public endpoints

**Route not found**
- Verify route in `hooks.py` `website_route_rules`
- Run `bench --site <site> clear-cache`

**DocType changes not reflecting**
- Run `bench --site <site> migrate`
- Clear cache

### Debugging

```python
# debug.py
def execute():
    import frappe
    settings = frappe.get_single("CV Site Settings")
    print(settings.as_dict())

# Run
bench --site <site> execute selfmade_cv.debug.execute
```

### Logs

- Worker logs: `logs/worker.log`
- Web logs: `logs/web.log`
- Error log: `/app/error-log`

---

*Selfmade CV Developer Documentation - Version 1.0*
