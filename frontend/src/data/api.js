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
  
  if (data.message) {
    return data.message
  }
  return data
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
  if (result.message) {
    return result.message
  }
  return result
}

export async function getHome() {
  return fetchAPI('get_home')
}

export async function getPageIntros() {
  return fetchAPI('get_page_intros')
}

export async function getAbout() {
  return fetchAPI('get_about')
}

export async function getAllUpdates() {
  return fetchAPI('get_all_updates')
}

export async function getCareer() {
  return fetchAPI('get_career')
}

export async function getEducation() {
  return fetchAPI('get_education')
}

export async function getProjects() {
  return fetchAPI('get_projects')
}

export async function getProject(slug) {
  return fetchAPI('get_project', { slug })
}

export async function getBlogCategories() {
  return fetchAPI('get_blog_categories')
}

export async function getPosts(category = null) {
  return fetchAPI('get_posts', { category })
}

export async function getPost(slug) {
  return fetchAPI('get_post', { slug })
}

export async function getInvestments() {
  return fetchAPI('get_investments')
}

export async function getStudio() {
  return fetchAPI('get_studio')
}

export async function getArtwork(name) {
  return fetchAPI('get_artwork', { name })
}

export async function getExhibition(name) {
  return fetchAPI('get_exhibition', { name })
}

export async function getReadingListCategories() {
  return fetchAPI('get_reading_list_categories')
}

export async function getReadingList(category = null, recentOnly = false) {
  const params = { category }
  if (recentOnly) {
    params.recent_only = true
  }
  return fetchAPI('get_reading_list', params)
}

export async function getAestheticGoodCategories() {
  return fetchAPI('get_aesthetic_good_categories')
}

export async function getAestheticGoods(category = null) {
  return fetchAPI('get_aesthetic_goods', { category })
}

export async function getTalentRoles() {
  return fetchAPI('get_talent_roles')
}

export async function getTalent(role = null) {
  return fetchAPI('get_talent', { role })
}

export async function getNewsletterCategories() {
  return fetchAPI('get_newsletter_categories')
}

export async function getNewsletters(category = null) {
  return fetchAPI('get_newsletters', { category })
}

export async function getPodcastCategories() {
  return fetchAPI('get_podcast_categories')
}

export async function getPodcasts(category = null) {
  return fetchAPI('get_podcasts', { category })
}

export async function checkUserAccess() {
  return fetchAPI('check_user_access')
}

export async function login(usr, pwd) {
  return postAPI('login', { usr, pwd })
}

export async function logout() {
  return postAPI('logout')
}

export async function purgeSampleData() {
  return postAPI('purge_sample_data')
}

export async function regenerateSampleData() {
  return postAPI('regenerate_sample_data')
}

export async function getVisitorLocation() {
  return fetchAPI('get_visitor_location')
}

// CV Site Settings
export async function getCvSiteSettings() {
  return fetchAPI('get_cv_site_settings')
}

export async function saveSiteSettings(field, value) {
  return postAPI('save_site_settings', { field, value })
}

export async function saveUpdate(idx, data) {
  return postAPI('save_update', { idx, ...data })
}

export async function addUpdate(data) {
  return postAPI('add_update', data)
}

export async function deleteUpdate(idx) {
  return postAPI('delete_update', { idx })
}

export async function saveCareer(name, data) {
  return postAPI('save_career', { name, ...data })
}

export async function saveEducation(name, data) {
  return postAPI('save_education', { name, ...data })
}

export async function saveProject(name, data) {
  return postAPI('save_project', { name, ...data })
}

export async function saveBlogPost(name, data) {
  return postAPI('save_blog_post', { name, ...data })
}

export async function addCareer(data) {
  return postAPI('add_career', data)
}

export async function deleteCareer(name) {
  return postAPI('delete_career', { name })
}

export async function addEducation(data) {
  return postAPI('add_education', data)
}

export async function deleteEducation(name) {
  return postAPI('delete_education', { name })
}

// Projects
export async function addProject(data) {
  return postAPI('add_project', data)
}

export async function deleteProject(name) {
  return postAPI('delete_project', { name })
}

// Blog Posts
export async function addBlogPost(data) {
  return postAPI('add_blog_post', data)
}

export async function deleteBlogPost(name) {
  return postAPI('delete_blog_post', { name })
}

// Investments
export async function saveInvestment(name, data) {
  return postAPI('save_investment', { name, ...data })
}

export async function addInvestment(data) {
  return postAPI('add_investment', data)
}

export async function deleteInvestment(name) {
  return postAPI('delete_investment', { name })
}

// Reading List
export async function saveReadingListEntry(name, data) {
  return postAPI('save_reading_list_entry', { name, ...data })
}

export async function addReadingListEntry(data) {
  return postAPI('add_reading_list_entry', data)
}

export async function deleteReadingListEntry(name) {
  return postAPI('delete_reading_list_entry', { name })
}

// Newsletters
export async function saveNewsletter(name, data) {
  return postAPI('save_newsletter', { name, ...data })
}

export async function addNewsletter(data) {
  return postAPI('add_newsletter', data)
}

export async function deleteNewsletter(name) {
  return postAPI('delete_newsletter', { name })
}

// Podcasts
export async function savePodcast(name, data) {
  return postAPI('save_podcast', { name, ...data })
}

export async function addPodcast(data) {
  return postAPI('add_podcast', data)
}

export async function deletePodcast(name) {
  return postAPI('delete_podcast', { name })
}
