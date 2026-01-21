import frappe

no_cache = 1
base_template_path = "www/cv.html"

def get_context(context):
    csrf_token = frappe.sessions.get_csrf_token()
    frappe.db.commit()
    
    # Get settings
    try:
        settings = frappe.get_single("CV Site Settings")
        site_path = settings.site_path
        if site_path:
            site_path = site_path.strip().strip("/")
        else:
            site_path = ""
        owner_name = settings.owner_name or "Portfolio"
        slogan = settings.slogan or ""
    except Exception:
        site_path = "cv"
        owner_name = "Portfolio"
        slogan = ""
    
    # If site_path is empty, the root URL should be used, not /cv
    # But we still serve the CV at /cv as a fallback
    if not site_path:
        site_path = "cv"
    
    # Base path for Vue router (with leading and trailing slashes)
    base_path = f"/{site_path}/"
    
    context.csrf_token = csrf_token
    context.base_path = base_path
    context.owner_name = owner_name
    context.slogan = slogan
    context.no_breadcrumbs = True
    context.no_header = True
    context.no_footer = True
    return context
