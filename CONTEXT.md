# Selfmade CV - Frappe App Context Summary

A personal CV/portfolio website built as a Frappe app, inspired by SJ.land.

## Quick Reference

### Commands
```bash
# Frontend build
cd apps/selfmade_cv/frontend && yarn build

# Copy assets to sites
cp -r apps/selfmade_cv/selfmade_cv/public/* sites/assets/selfmade_cv/

# Migrate
bench --site <site> migrate

# Seed sample data
bench --site <site> console
>>> from selfmade_cv.install import seed_sample_data; seed_sample_data()
```

## Architecture Overview

```
apps/selfmade_cv/
├── frontend/                          # Vue 3 SPA (Vite + Tailwind)
│   ├── src/
│   │   ├── pages/                     # Route pages (14 pages)
│   │   ├── components/                # Reusable components (7 components)
│   │   ├── data/api.js                # Frappe API wrapper
│   │   ├── utils/                     # greetings.js, theme.js
│   │   ├── App.vue, main.js, index.css
│   ├── vite.config.js, package.json, tailwind.config.js
└── selfmade_cv/
    ├── api.py                         # @frappe.whitelist endpoints
    ├── hooks.py                       # Route rules, after_install
    ├── install.py                     # seed_sample_data(), purge_sample_data()
    ├── www/cv.html, cv.py             # SPA entry point
    ├── public/frontend/assets/        # Built frontend assets
    ├── workspace/cv/cv.json           # Frappe Desk workspace
    └── selfmade_cv/doctype/           # All DocTypes
```

## DocTypes

### Single DocTypes
| Name | Purpose |
|------|---------|
| CV Site Settings | Profile, social links, homepage sections, embeds, updates |
| Selfmade CV Settings | App settings (load_sample_data flag) |

### Child Tables
| Name | Parent | Fields |
|------|--------|--------|
| CV Update | CV Site Settings | title, content, date, icon |
| CV Homepage Section | CV Site Settings | section_column, section_row, content_text, link_text, link_url, is_external_link |
| CV Project Tag | CV Project | tag_name |
| Reading Tag | Reading List Entry | tag |
| Talent Tag | Talent Entry | tag |

### Regular DocTypes
| Name | Key Fields |
|------|------------|
| CV Project | title, slug, date, category, description, cover_image, link, tags[] |
| Blog Post | title, slug, publish_date, summary, content |
| Career Experience | company, role, company_logo, start_date, end_date, is_current, location, summary, responsibilities, achievements, contributions, company_url, linkedin_url |
| Investment | title, type (Private/Public), description, logo |
| Boutique Item | title, sku, description, image, download_link |
| Reading List Entry | title, url, category, notes, tags[] |
| Aesthetic Good | title, category, brand, description, image |
| Talent Entry | talent_name, role, website, notable_work, tags[] |
| Newsletter Entry | newsletter_name, url, description |
| Podcast Entry | podcast_name, url, description |

## API Endpoints (api.py)

All at `/api/method/selfmade_cv.api.<endpoint>`

### Guest Endpoints (@frappe.whitelist(allow_guest=True))
- `get_home` - Homepage data (profile, slogan, homepage_sections, updates[:4])
- `get_about` - About page (profile, social links, linkedin_embeds, instagram_embeds)
- `get_all_updates` - All updates
- `get_career` - All Career Experience docs
- `get_projects` / `get_project(slug)` - Projects with tags
- `get_posts` / `get_post(slug)` - Blog posts
- `get_investments` - Grouped by type (private/public)
- `get_boutique` - All boutique items
- `get_reading_list(category?)` - Reading entries with tags
- `get_aesthetic_goods(category?)` - Aesthetic goods
- `get_talent(role?)` - Talent entries with tags
- `get_newsletters` / `get_podcasts`
- `check_user_access` - Returns `{has_access, is_guest}` for role-based UI

### Authenticated Endpoints (@frappe.whitelist())
- `purge_sample_data` - Remove all sample data
- `regenerate_sample_data` - Re-seed sample data

## Frontend Structure

### Pages (src/pages/)
1. HomePage.vue - Dynamic greeting, profile pic, homepage sections grid, updates
2. AboutPage.vue - Intro, contact card, 4 tabs (Updates, Career, LinkedIn, Instagram)
3. ProjectsPage.vue / ProjectDetailPage.vue
4. WritingPage.vue / PostDetailPage.vue
5. InvestmentsPage.vue - Private/Public grouped
6. BoutiquePage.vue
7. ReadingListPage.vue - Category filter
8. AestheticGoodsPage.vue - Category filter
9. TalentPage.vue - Role filter
10. NewslettersPage.vue
11. PodcastsPage.vue
12. SettingsPage.vue - Admin only

### Components (src/components/)
- NavBar.vue - Fixed left sidebar (56px wide), 3 sections
- ContactPane.vue - Modal overlay ("/"), email copy, calendly, socials
- ThemeToggle.vue - Fixed bottom-right, 3-way toggle (light/dark/auto)
- UpdateCard.vue - Displays update with optional compact mode
- ContentCard.vue - Generic card component
- CareerPopup.vue - Modal for career details
- LinkIcon.vue - External/internal link indicator

### Keyboard Shortcuts
| Key | Action |
|-----|--------|
| 1-6 | Main nav (Home, About, Projects, Writing, Investments, Boutique) |
| 7-9 | Resources (Reading, Aesthetic Goods, Talent) |
| 0 | Newsletters |
| p | Podcasts |
| / | Open contact pane |
| Escape | Close contact pane |

### API Wrapper (src/data/api.js)
```javascript
const BASE_URL = '/api/method/selfmade_cv.api'
// fetchAPI(endpoint, params) - GET requests
// postAPI(endpoint, data) - POST with CSRF token
export async function getHome() { return fetchAPI('get_home') }
// ... all other endpoints exported
```

### Theme System (src/utils/theme.js)
- Stored in localStorage as 'selfmade-cv-theme'
- Values: 'light', 'dark', 'auto'
- Applies `.dark` class to `<html>`
- Listens to `prefers-color-scheme` media query for auto mode

### Greetings (src/utils/greetings.js)
- Time-based: morning (5-12), afternoon (12-17), evening (17-21), general (night)
- Multi-language: en, es, fr, de, it, ja, zh, ar, pt, ru
- Prefers user's browser language 50% of the time, otherwise random

## CSS Variables

```css
:root {
  --font-heading: 'Montserrat', system-ui, sans-serif;
  --font-body: 'Gotham', 'Montserrat', system-ui, sans-serif;
  --bg-primary: #ffffff;      /* .dark: #0a0a0a */
  --bg-secondary: #fafafa;    /* .dark: #171717 */
  --bg-tertiary: #f5f5f5;     /* .dark: #262626 */
  --bg-elevated: #ffffff;     /* .dark: #1f1f1f */
  --text-primary: #171717;    /* .dark: #fafafa */
  --text-secondary: #525252;  /* .dark: #a3a3a3 */
  --text-muted: #737373;
  --border-color: #e5e5e5;    /* .dark: #404040 */
  --border-subtle: #f5f5f5;   /* .dark: #262626 */
  --accent: #171717;          /* .dark: #fafafa */
  --accent-text: #ffffff;     /* .dark: #171717 */
}
```

## Styling Classes (index.css)
- `.btn`, `.btn-primary`, `.btn-secondary` - Button styles
- `.card` - Card with border and hover effect
- `.contact-overlay`, `.contact-pane` - Modal overlay styles
- `.kbd` - Keyboard shortcut badge
- `.prose` - Blog content typography (h1, h2, h3, p, ul, ol, code, pre, blockquote)

## Hooks (hooks.py)

```python
website_route_rules = [
    {"from_route": "/cv", "to_route": "cv"},
    {"from_route": "/cv/<path:app_path>", "to_route": "cv"},
]
after_install = "selfmade_cv.install.after_install"
```

## www/cv.py Context
```python
no_cache = 1
context.csrf_token = frappe.sessions.get_csrf_token()
context.no_breadcrumbs = True
context.no_header = True
context.no_footer = True
```

## Access Control
- Guest users can access all public pages
- Settings page only visible to: Administrator, System Manager, Website Manager
- App.vue uses router.beforeEach to redirect guests from /settings to /

## Vite Config (vite.config.js)
- Output: `../selfmade_cv/public/frontend`
- Base path: `/cv/`
- Proxy: `/api` and `/files` to localhost:8000
- Dev port: 8080

## Sample Data (install.py)
Creates:
- CV Site Settings (Samuel Johnson profile, 6 homepage sections, 4 updates)
- 3 Career Experiences (Coinbase, Compound Planning, Stripe)
- 4 CV Projects with tags
- 2 Blog Posts with markdown content
- 6 Investments (4 Private, 2 Public)
- 2 Boutique Items, 2 Reading List entries, 2 Aesthetic Goods
- 2 Talent entries, 2 Newsletters, 2 Podcasts

## File Paths
| Component | Path |
|-----------|------|
| Backend API | apps/selfmade_cv/selfmade_cv/api.py |
| Hooks | apps/selfmade_cv/selfmade_cv/hooks.py |
| Install/Seed | apps/selfmade_cv/selfmade_cv/install.py |
| SPA Entry | apps/selfmade_cv/selfmade_cv/www/cv.html, cv.py |
| DocTypes | apps/selfmade_cv/selfmade_cv/selfmade_cv/doctype/ |
| Vue App | apps/selfmade_cv/frontend/src/App.vue |
| Routes | apps/selfmade_cv/frontend/src/main.js |
| API Client | apps/selfmade_cv/frontend/src/data/api.js |
| CSS | apps/selfmade_cv/frontend/src/index.css |
| Vite Config | apps/selfmade_cv/frontend/vite.config.js |
| Built Assets | apps/selfmade_cv/selfmade_cv/public/frontend/assets/ |

## Known Patterns

1. **Child Tables**: Use `parent`, `parentfield`, `parenttype` columns
2. **Single DocTypes**: Use `frappe.get_single("DocType Name")`
3. **Guest API**: Always `@frappe.whitelist(allow_guest=True)`
4. **CSRF Token**: Passed via `window.csrf_token` in cv.html, used in postAPI()
5. **Theme Variables**: All colors use `var(--xxx)` for dark/light mode
6. **Icons**: Inline SVG (no icon library), consistent 3.5x3.5 or 4x4 sizing
7. **NavBar**: Fixed left 14rem (56px) wide, main content has `ml-56`
8. **Responsive**: Currently desktop-focused, uses 3-column grid on homepage
