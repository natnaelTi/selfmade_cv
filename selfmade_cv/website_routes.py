import frappe

def get_website_route_rules():
    """Generate dynamic website route rules based on CV Site Settings"""
    try:
        site_path = frappe.db.get_single_value("CV Site Settings", "site_path")
        
        # Default to empty (root URL) if not set
        if site_path:
            site_path = site_path.strip().strip("/")
        else:
            site_path = ""
        
        if site_path:
            return [
                {"from_route": f"/{site_path}", "to_route": "cv"},
                {"from_route": f"/{site_path}/<path:app_path>", "to_route": "cv"},
            ]
        else:
            # Root URL
            return [
                {"from_route": "/", "to_route": "cv"},
                {"from_route": "/<path:app_path>", "to_route": "cv"},
            ]
    except Exception:
        # Fallback to root URL if settings don't exist yet
        return [
            {"from_route": "/", "to_route": "cv"},
            {"from_route": "/<path:app_path>", "to_route": "cv"},
        ]
