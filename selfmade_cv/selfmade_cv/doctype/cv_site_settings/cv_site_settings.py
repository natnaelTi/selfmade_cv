import frappe
from frappe import _
from frappe.model.document import Document
import re

# Reserved paths that cannot be used for the CV site
RESERVED_PATHS = [
    "api", "app", "assets", "backups", "desk", "files", "login", "logout",
    "me", "private", "public", "session_status", "sitemap", "website_script",
    "raven", "crm", "insights", "builder", "gameplan", "hrms", "print",
    "printview", "qrcode", "robots.txt", "favicon.ico", "manifest.json",
]

class CVSiteSettings(Document):
    def validate(self):
        self.validate_site_path()
        
        if self.studio_enabled and self.studio_artist:
            if not self.studio_bio:
                # Auto-fill bio from artist if empty
                if frappe.db.exists("Artist", self.studio_artist):
                    artist = frappe.get_doc("Artist", self.studio_artist)
                    if artist.artist_bio:
                        self.studio_bio = artist.artist_bio
    
    def validate_site_path(self):
        if not self.site_path:
            return  # Empty path means root URL
        
        # Clean and normalize the path
        path = self.site_path.strip().strip("/").lower()
        
        # Only allow alphanumeric, hyphens, and underscores
        if not re.match(r'^[a-z0-9_-]+$', path):
            frappe.throw(_("Site path can only contain letters, numbers, hyphens, and underscores"))
        
        # Check reserved paths
        if path in RESERVED_PATHS:
            frappe.throw(_("'{0}' is a reserved path and cannot be used").format(path))
        
        # Check if path conflicts with existing www pages
        www_path = frappe.get_app_path("frappe", "www")
        if frappe.os.path.exists(frappe.os.path.join(www_path, f"{path}.html")) or \
           frappe.os.path.exists(frappe.os.path.join(www_path, f"{path}.py")):
            frappe.throw(_("'{0}' conflicts with an existing page").format(path))
        
        # Update to cleaned path
        self.site_path = path


@frappe.whitelist()
def get_artist_bio(artist_name):
    """Get artist bio for auto-filling in settings"""
    if not artist_name or not frappe.db.exists("Artist", artist_name):
        return ""
    
    artist = frappe.get_doc("Artist", artist_name)
    return artist.artist_bio or ""
