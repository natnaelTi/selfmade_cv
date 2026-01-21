app_name = "selfmade_cv"
app_title = "Selfmade CV"
app_publisher = "Selfmade"
app_description = "Personal CV website inspired by SJ.land"
app_email = "dev@selfmade.com"
app_license = "MIT"

# After install hook
after_install = "selfmade_cv.install.after_install"

# Don't include in desk build (we use Vite separately)
app_include_css = []
app_include_js = []

# Website route rules for SPA frontend
# These rules route SPA paths to index.html while preserving Frappe's standard routes
website_route_rules = [
    # SPA routes - all frontend paths should serve index.html
    {"from_route": "/about", "to_route": "index"},
    {"from_route": "/projects", "to_route": "index"},
    {"from_route": "/projects/<path:app_path>", "to_route": "index"},
    {"from_route": "/writing", "to_route": "index"},
    {"from_route": "/writing/<path:app_path>", "to_route": "index"},
    {"from_route": "/investments", "to_route": "index"},
    {"from_route": "/studio", "to_route": "index"},
    {"from_route": "/studio/<path:app_path>", "to_route": "index"},
    {"from_route": "/reading", "to_route": "index"},
    {"from_route": "/aesthetic-goods", "to_route": "index"},
    {"from_route": "/talent", "to_route": "index"},
    {"from_route": "/newsletters", "to_route": "index"},
    {"from_route": "/podcasts", "to_route": "index"},
    {"from_route": "/settings", "to_route": "index"},
    # Custom path routes (legacy /cv path or custom paths)
    {"from_route": "/cv", "to_route": "cv"},
    {"from_route": "/cv/<path:app_path>", "to_route": "cv"},
]

# Use website_redirects to redirect /index to /
website_redirects = [
    {"source": "/index", "target": "/"},
]

# Override the home page to serve CV frontend
home_page = "index"

# Hook to override home page for all users (including guests)
get_website_user_home_page = "selfmade_cv.overrides.get_home_page"

# Doc Events
doc_events = {
	"CV Project": {
		"before_save": "selfmade_cv.events.make_project_files_public",
	}
}

# Scheduled Tasks
scheduler_events = {
	# "daily": [
	# 	"selfmade_cv.tasks.daily"
	# ],
}
