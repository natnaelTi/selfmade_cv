import frappe

no_cache = 1
base_template_path = "www/index.html"

def get_context(context):
    # Check if CV should be served at root
    try:
        site_path = frappe.db.get_single_value("CV Site Settings", "site_path")
        if site_path and site_path.strip():
            # Site is configured for a custom path, not root - show 404
            frappe.throw("Page not found", frappe.PageDoesNotExistError)
    except frappe.DoesNotExistError:
        pass  # Settings don't exist yet, serve CV at root
    except frappe.PageDoesNotExistError:
        raise
    except Exception:
        pass  # Any other error, try to serve CV
    
    csrf_token = frappe.sessions.get_csrf_token()
    frappe.db.commit()
    
    # Get settings for meta tags
    try:
        settings = frappe.get_single("CV Site Settings")
        owner_name = settings.owner_name or "Portfolio"
        slogan = settings.slogan or ""
    except Exception:
        owner_name = "Portfolio"
        slogan = ""
    
    context.csrf_token = csrf_token
    context.base_path = "/"
    context.owner_name = owner_name
    context.slogan = slogan
    context.no_breadcrumbs = True
    context.no_header = True
    context.no_footer = True
    return context
