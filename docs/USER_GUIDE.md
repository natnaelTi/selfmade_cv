# Selfmade CV - User Guide

A modern, elegant personal CV/portfolio website built on the Frappe framework.

---

## Table of Contents

1. [Getting Started](#getting-started)
2. [Navigating Your Site](#navigating-your-site)
3. [Managing Your Profile](#managing-your-profile)
4. [Content Management](#content-management)
5. [Page Types](#page-types)
6. [Theme & Appearance](#theme--appearance)
7. [Keyboard Shortcuts](#keyboard-shortcuts)
8. [Contact Pane](#contact-pane)
9. [Settings Page](#settings-page)

---

## Getting Started

### Accessing Your Site

Your CV site is accessible at your configured URL (typically `/` or `/cv`). The site works for:

- **Guests**: View all public content
- **Authenticated Users**: Access Settings and edit content inline (with CV Editor role)

### First-Time Setup

1. **Login**: Click the login button in the sidebar
2. **Configure Profile**: Navigate to Settings → Profile tab
3. **Upload Images**: Add profile picture and logos
4. **Enable Pages**: Choose which sections to display
5. **Add Content**: Start adding projects, blog posts, and other content

---

## Navigating Your Site

### Sidebar Navigation

| Section | Description |
|---------|-------------|
| **Home** | Landing page with greeting, profile, and updates |
| **About** | Detailed bio with career history and education |
| **Projects** | Portfolio of your work |
| **Writing** | Blog posts and articles |
| **Investments** | Private and public investments |
| **Studio** | Art/creative work (requires selfmade_artist app) |
| **Reading** | Curated reading list |
| **Aesthetic Goods** | Products you recommend |
| **Talent** | People and companies you admire |
| **Newsletters** | Newsletter recommendations |
| **Podcasts** | Podcast recommendations |
| **Settings** | Site configuration (admin only) |

### Mobile Navigation

- Tap hamburger menu (☰) to open sidebar
- Tap chat icon to open contact pane
- Sidebar slides in from the left

---

## Managing Your Profile

### Basic Information (Settings → Profile)

- **Owner Name**: Your full name on the homepage
- **Slogan**: A tagline or brief description
- **Email**: Contact email address
- **Calendly URL**: Link for scheduling meetings

### Profile Pictures

Upload separate images for light and dark modes. Dark mode falls back to light mode image if not set.

### Social Links

Add your social media profiles (LinkedIn, Twitter, GitHub, etc.) with platform name and URL.

---

## Content Management

### Two Ways to Manage Content

1. **Frontend Edit Mode**: Toggle edit mode from sidebar (pencil icon) for inline editing
2. **Frappe Desk**: Access full admin at `/app/cv-site-settings`

### Edit Mode

When logged in with CV Editor role:
1. Click pencil icon in sidebar to enable edit mode
2. Editable fields become clickable/typeable
3. Changes save automatically
4. Click pencil again to exit

---

## Page Types

### Home Page

- **Dynamic Greeting**: Time-based greeting in visitor's language (30+ languages)
- **Profile Picture**: Your uploaded image
- **Name & Slogan**: Your identity
- **Homepage Sections**: 3-column × 2-row grid of tips and links
- **Recent Updates**: Latest 4 updates with "View All" link

### About Page

Tabs: Updates, Career, Education, LinkedIn/Instagram embeds

### Projects Page

Portfolio with cover images, tags, categories, and detail views.

### Writing Page

Blog with category filtering, markdown support, and featured post option.

### Investments Page

Private and public investments with logos, descriptions, and status tracking.

### Studio Page

Art/creative work display (requires selfmade_artist app integration).

### Reading List, Aesthetic Goods, Talent, Newsletters, Podcasts

Curated recommendations with categories, tags, and external links.

---

## Theme & Appearance

### Theme Toggle (Bottom-Right Corner)

- **Light Mode** (☀️): White background
- **Dark Mode** (🌙): Dark background
- **Auto Mode** (◐): Follows system preference

### Branding Options (Settings → Branding)

- Favicon (browser tab icon)
- Header Logo (mobile, light/dark versions)
- Sidebar Logo (desktop, light/dark versions)

If no logo uploaded, name initials are displayed.

---

## Keyboard Shortcuts

### Navigation Keys

| Key | Page | Key | Page |
|-----|------|-----|------|
| `1` | Home | `6` | Studio |
| `2` | About | `7` | Reading |
| `3` | Projects | `8` | Aesthetic Goods |
| `4` | Writing | `9` | Talent |
| `5` | Investments | `0` | Newsletters |
| `p` | Podcasts | | |

### Other Shortcuts

| Key | Action |
|-----|--------|
| `/` | Open contact pane |
| `Escape` | Close pane/menu |
| `[` | Toggle sidebar collapse |

---

## Contact Pane

Press `/` or click contact button to open:

- **Email**: Click to copy
- **Schedule Call**: Calendly link
- **Social Links**: Quick access to all profiles

Close with `Escape`, clicking outside, or X button.

---

## Settings Page

Access at `/settings` (requires System Manager, Website Manager, or CV Editor role).

### Tabs

| Tab | Purpose |
|-----|---------|
| **Profile** | Name, slogan, email, Calendly |
| **Branding** | Logos, favicon, profile pictures |
| **Pages** | Toggle page visibility |
| **Page Intros** | Introduction text for each page |
| **Studio** | Artist selection, studio URL, bio |
| **Embeds** | LinkedIn/Instagram embed codes |
| **Sample Data** | Regenerate or purge demo content |

---

## User Roles

| Role | Permissions |
|------|-------------|
| Guest | View public content |
| CV Editor | Edit content inline |
| Website Manager | Full content access |
| System Manager | Full system access |
| Administrator | Complete access |

---

## Quick Reference URLs

| URL | Description |
|-----|-------------|
| `/` | Homepage |
| `/about` | About page |
| `/projects` | Projects list |
| `/projects/:slug` | Project detail |
| `/writing` | Blog posts |
| `/writing/:slug` | Post detail |
| `/settings` | Configuration |
| `/app` | Frappe Desk |

---

*Selfmade CV - Build your personal brand with elegance.*
