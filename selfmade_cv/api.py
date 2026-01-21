import frappe
from frappe import _
import requests

@frappe.whitelist(allow_guest=True)
def get_visitor_location():
    """Get visitor's country based on IP address"""
    try:
        ip = frappe.local.request.headers.get('X-Forwarded-For', frappe.local.request.remote_addr)
        if ip:
            ip = ip.split(',')[0].strip()
        
        if ip in ['127.0.0.1', 'localhost', '::1']:
            return {"status": "success", "data": {"country_code": "US", "country": "United States"}}
        
        response = requests.get(f"http://ip-api.com/json/{ip}?fields=status,country,countryCode", timeout=2)
        data = response.json()
        
        if data.get('status') == 'success':
            return {
                "status": "success",
                "data": {
                    "country_code": data.get('countryCode', 'US'),
                    "country": data.get('country', 'United States')
                }
            }
    except Exception:
        pass
    
    return {"status": "success", "data": {"country_code": "US", "country": "United States"}}

@frappe.whitelist(allow_guest=True)
def get_page_intros():
    """Return all page introduction texts"""
    settings = frappe.get_single("CV Site Settings")
    
    return {
        "status": "success",
        "data": {
            "about": settings.about_intro or "",
            "projects": settings.projects_intro or "",
            "writing": settings.writing_intro or "",
            "investments": settings.investments_intro or "",
            "studio": settings.studio_intro or "",
            "reading": settings.reading_intro or "",
            "aesthetic_goods": settings.aesthetic_goods_intro or "",
            "talent": settings.talent_intro or "",
            "newsletters": settings.newsletters_intro or "",
            "podcasts": settings.podcasts_intro or ""
        }
    }

def get_initials(name):
    """Get initials from a full name"""
    if not name:
        return "CV"
    words = name.strip().split()
    if len(words) >= 2:
        return (words[0][0] + words[-1][0]).upper()
    elif len(words) == 1:
        return words[0][0].upper()
    return "CV"

@frappe.whitelist(allow_guest=True)
def get_home():
    """Return site settings and latest updates for homepage"""
    settings = frappe.get_single("CV Site Settings")
    
    initials = get_initials(settings.owner_name)
    
    updates = []
    if settings.update_order:
        for update in settings.update_order[:4]:
            updates.append({
                "title": update.title,
                "content": update.content,
                "date": update.date,
                "icon": update.icon,
                "url": update.url,
                "is_external": update.is_external
            })
    
    homepage_sections = []
    if settings.homepage_sections:
        for section in settings.homepage_sections:
            homepage_sections.append({
                "column": section.section_column,
                "row": section.section_row,
                "content_text": section.content_text,
                "link_text": section.link_text,
                "link_url": section.link_url,
                "is_external_link": section.is_external_link
            })
    
    featured_post = None
    if settings.featured_post:
        post = frappe.get_doc("Blog Post", settings.featured_post)
        featured_post = {
            "title": post.title,
            "slug": post.slug,
            "summary": post.summary
        }
    
    social_links = []
    if settings.social_links:
        for link in settings.social_links:
            social_links.append({
                "platform": link.platform,
                "url": link.url
            })
    
    # Page visibility settings
    pages_enabled = {
        "about": settings.about_enabled,
        "projects": settings.projects_enabled,
        "writing": settings.writing_enabled,
        "investments": settings.investments_enabled,
        "studio": settings.studio_enabled,
        "reading": settings.reading_enabled,
        "aesthetic_goods": settings.aesthetic_goods_enabled,
        "talent": settings.talent_enabled,
        "newsletters": settings.newsletters_enabled,
        "podcasts": settings.podcasts_enabled,
    }
    
    return {
        "status": "success",
        "data": {
            "header_logo": settings.header_logo,
            "header_logo_dark": settings.header_logo_dark,
            "sidebar_logo": settings.sidebar_logo,
            "sidebar_logo_dark": settings.sidebar_logo_dark,
            "favicon": settings.favicon,
            "initials": initials,
            "profile_picture": settings.profile_picture,
            "profile_picture_dark": settings.profile_picture_dark,
            "owner_name": settings.owner_name,
            "slogan": settings.slogan,
            "email": settings.email,
            "calendly_url": settings.calendly_url,
            "social_links": social_links,
            "about_intro": settings.about_intro,
            "homepage_tip": settings.homepage_tip,
            "homepage_sections": homepage_sections,
            "featured_post": featured_post,
            "updates": updates,
            "pages_enabled": pages_enabled,
            "studio_url": settings.studio_url
        }
    }

@frappe.whitelist(allow_guest=True)
def get_all_updates():
    """Return all updates"""
    settings = frappe.get_single("CV Site Settings")
    
    updates = []
    if settings.update_order:
        for update in settings.update_order:
            updates.append({
                "title": update.title,
                "content": update.content,
                "date": update.date,
                "icon": update.icon,
                "url": update.url,
                "is_external": update.is_external
            })
    
    return {"status": "success", "data": updates}

@frappe.whitelist(allow_guest=True)
def get_education():
    """Return all education entries"""
    education = frappe.get_all(
        "Education Entry",
        fields=["name", "institution", "degree", "field_of_study", "institution_logo", 
                "start_date", "end_date", "is_current", "location", "description",
                "grade", "activities", "institution_url", "certificate_url"],
        order_by="start_date desc"
    )
    
    return {"status": "success", "data": education}

@frappe.whitelist(allow_guest=True)
def get_career():
    """Return all career experiences"""
    careers = frappe.get_all(
        "Career Experience",
        fields=["name", "company", "role", "company_logo", "start_date", "end_date", 
                "is_current", "location", "summary", "responsibilities", 
                "achievements", "contributions", "company_url", "linkedin_url",
                "reference_name", "reference_title", "reference_email", 
                "reference_phone", "reference_linkedin"],
        order_by="start_date desc"
    )
    
    return {"status": "success", "data": careers}

@frappe.whitelist(allow_guest=True)
def get_about():
    """Return about page data including social embeds"""
    settings = frappe.get_single("CV Site Settings")
    
    linkedin_embeds = []
    if settings.linkedin_embed_codes:
        linkedin_embeds = [e.strip() for e in settings.linkedin_embed_codes.split('\n') if e.strip()]
    
    instagram_embeds = []
    if settings.instagram_embed_codes:
        instagram_embeds = [e.strip() for e in settings.instagram_embed_codes.split('\n') if e.strip()]
    
    social_links = []
    if settings.social_links:
        for link in settings.social_links:
            social_links.append({
                "platform": link.platform,
                "url": link.url
            })
    
    return {
        "status": "success",
        "data": {
            "profile_picture": settings.profile_picture,
            "owner_name": settings.owner_name,
            "about_intro": settings.about_intro,
            "email": settings.email,
            "calendly_url": settings.calendly_url,
            "social_links": social_links,
            "linkedin_embeds": linkedin_embeds,
            "instagram_embeds": instagram_embeds
        }
    }

@frappe.whitelist(allow_guest=True)
def get_projects():
    """Return all projects with their cover images and tags"""
    projects = frappe.get_all(
        "CV Project",
        fields=["name", "title", "slug", "date", "category", "description", "cover_image", "link"],
        order_by="date desc"
    )
    
    for project in projects:
        project["tags"] = frappe.get_all(
            "CV Project Tag",
            filters={"parent": project["name"]},
            fields=["tag_name"],
            pluck="tag_name"
        )
    
    return {"status": "success", "data": projects}

@frappe.whitelist(allow_guest=True)
def get_project(slug):
    """Return a single project by slug"""
    if not slug:
        return {"status": "error", "message": "Slug is required"}
    
    if not frappe.db.exists("CV Project", {"slug": slug}):
        return {"status": "error", "message": "Project not found"}
    
    project = frappe.get_doc("CV Project", {"slug": slug})
    
    return {
        "status": "success",
        "data": {
            "name": project.name,
            "title": project.title,
            "slug": project.slug,
            "date": project.date,
            "category": project.category,
            "description": project.description,
            "cover_image": project.cover_image,
            "link": project.link,
            "tags": [t.tag_name for t in project.tags]
        }
    }

@frappe.whitelist(allow_guest=True)
def get_blog_categories():
    """Return all blog post categories"""
    categories = frappe.get_all(
        "Blog Post Category",
        fields=["name", "category_name"],
        order_by="category_name asc"
    )
    return {"status": "success", "data": [c["category_name"] for c in categories]}

@frappe.whitelist(allow_guest=True)
def get_posts(category=None):
    """Return all blog post summaries, optionally filtered by category"""
    filters = {}
    if category:
        filters["category"] = category
    
    posts = frappe.get_all(
        "Blog Post",
        filters=filters,
        fields=["name", "title", "slug", "publish_date", "summary", "category", "thumbnail"],
        order_by="publish_date desc"
    )
    
    return {"status": "success", "data": posts}

@frappe.whitelist(allow_guest=True)
def get_post(slug):
    """Return full blog post content by slug"""
    if not slug:
        return {"status": "error", "message": "Slug is required"}
    
    if not frappe.db.exists("Blog Post", {"slug": slug}):
        return {"status": "error", "message": "Post not found"}
    
    post = frappe.get_doc("Blog Post", {"slug": slug})
    
    return {
        "status": "success",
        "data": {
            "name": post.name,
            "title": post.title,
            "slug": post.slug,
            "publish_date": post.publish_date,
            "summary": post.summary,
            "content": post.content,
            "thumbnail": post.thumbnail
        }
    }

@frappe.whitelist(allow_guest=True)
def get_investments():
    """Return investments grouped by type (private vs public)"""
    investments = frappe.get_all(
        "Investment",
        fields=["name", "title", "type", "description", "logo", "website", 
                "investment_date", "is_active", "exit_date"],
        order_by="investment_date desc"
    )
    
    grouped = {"private": [], "public": []}
    for inv in investments:
        if inv["type"] == "Private":
            grouped["private"].append(inv)
        elif inv["type"] == "Public":
            grouped["public"].append(inv)
    
    return {"status": "success", "data": grouped}

@frappe.whitelist(allow_guest=True)
def get_studio():
    """Return studio settings and featured artworks/exhibitions"""
    settings = frappe.get_single("CV Site Settings")
    
    if not settings.studio_enabled:
        return {"status": "error", "message": "Studio is not enabled"}
    
    artist_data = None
    artworks = []
    exhibitions = []
    
    # Get artist information if selected
    if settings.studio_artist and frappe.db.exists("Artist", settings.studio_artist):
        artist = frappe.get_doc("Artist", settings.studio_artist)
        artist_data = {
            "name": artist.full_name,
            "first_name": artist.first_name,
            "bio": settings.studio_bio or artist.artist_bio,
            "profile_picture": artist.profile_picture,
            "email": artist.email_address,
            "phone": artist.primary_phone_number,
            "country": artist.residing_country,
            "show_studio_location": artist.show_studio_location,
            "studio_location": artist.studio_location if artist.show_studio_location else None
        }
    
    if frappe.db.exists("DocType", "Artwork") and settings.studio_artist:
        artworks = frappe.get_all(
            "Artwork",
            filters={"feature_in_cv": 1, "artist": settings.studio_artist},
            fields=["name", "title", "picture", "medium", "length", "width", "height", 
                    "uom", "description", "price", "for_sale", "completion_year", "artist"],
            order_by="modified desc"
        )
        for artwork in artworks:
            if artwork.get("medium"):
                medium_doc = frappe.get_doc("Medium", artwork["medium"])
                artwork["medium_name"] = medium_doc.medium_name if hasattr(medium_doc, 'medium_name') else artwork["medium"]
            if artwork.get("uom"):
                uom_doc = frappe.get_doc("UOM", artwork["uom"])
                artwork["uom_name"] = uom_doc.uom_name if hasattr(uom_doc, 'uom_name') else artwork["uom"]
    
    if frappe.db.exists("DocType", "Exhibition") and settings.studio_artist:
        # Get exhibitions where the selected artist is an exhibitor
        exhibition_names = frappe.get_all(
            "Exhibitor",
            filters={"exhibitor": settings.studio_artist, "parenttype": "Exhibition"},
            fields=["parent"],
            pluck="parent"
        )
        
        if exhibition_names:
            exhibitions = frappe.get_all(
                "Exhibition",
                filters={"feature_in_cv": 1, "name": ["in", exhibition_names]},
                fields=["name", "title", "banner", "opening_date", "closing_date", 
                        "gallery", "artists_statement", "curators_statement", "curator"],
                order_by="opening_date desc"
            )
            for exhibition in exhibitions:
                if exhibition.get("gallery"):
                    gallery_doc = frappe.get_doc("Gallery", exhibition["gallery"])
                    exhibition["gallery_name"] = gallery_doc.gallery_name if hasattr(gallery_doc, 'gallery_name') else exhibition["gallery"]
                    if hasattr(gallery_doc, 'address') and gallery_doc.address:
                        address_doc = frappe.get_doc("Address", gallery_doc.address)
                        exhibition["location"] = f"{address_doc.city}, {address_doc.country}" if hasattr(address_doc, 'city') else str(gallery_doc.address)
                
                exhibition["photos"] = frappe.get_all(
                    "Exhibition Picture",
                    filters={"parent": exhibition["name"]},
                    fields=["exhibition_photo", "location", "date", "description"],
                    order_by="idx asc"
                )
                
                if exhibition.get("curator"):
                    curator_doc = frappe.get_doc("Curator", exhibition["curator"])
                    exhibition["curator_name"] = curator_doc.curator_name if hasattr(curator_doc, 'curator_name') else exhibition["curator"]
    
    return {
        "status": "success",
        "data": {
            "studio_url": settings.studio_url,
            "studio_intro": settings.studio_intro,
            "artist": artist_data,
            "artworks": artworks,
            "exhibitions": exhibitions
        }
    }

@frappe.whitelist(allow_guest=True)
def get_artwork(name):
    """Return a single artwork by name"""
    if not name:
        return {"status": "error", "message": "Artwork name is required"}
    
    if not frappe.db.exists("Artwork", name):
        return {"status": "error", "message": "Artwork not found"}
    
    artwork = frappe.get_doc("Artwork", name)
    
    medium_name = artwork.medium
    if artwork.medium:
        medium_doc = frappe.get_doc("Medium", artwork.medium)
        medium_name = medium_doc.medium_name if hasattr(medium_doc, 'medium_name') else artwork.medium
    
    uom_name = artwork.uom
    if artwork.uom:
        uom_doc = frappe.get_doc("UOM", artwork.uom)
        uom_name = uom_doc.uom_name if hasattr(uom_doc, 'uom_name') else artwork.uom
    
    return {
        "status": "success",
        "data": {
            "name": artwork.name,
            "title": artwork.title,
            "picture": artwork.picture,
            "medium": medium_name,
            "length": artwork.length,
            "width": artwork.width,
            "height": artwork.height,
            "uom": uom_name,
            "description": artwork.description,
            "price": artwork.price,
            "for_sale": artwork.for_sale,
            "completion_year": artwork.completion_year
        }
    }

@frappe.whitelist(allow_guest=True)
def get_exhibition(name):
    """Return a single exhibition by name"""
    if not name:
        return {"status": "error", "message": "Exhibition name is required"}
    
    if not frappe.db.exists("Exhibition", name):
        return {"status": "error", "message": "Exhibition not found"}
    
    exhibition = frappe.get_doc("Exhibition", name)
    
    gallery_name = exhibition.gallery
    location = ""
    if exhibition.gallery:
        gallery_doc = frappe.get_doc("Gallery", exhibition.gallery)
        gallery_name = gallery_doc.gallery_name if hasattr(gallery_doc, 'gallery_name') else exhibition.gallery
        if hasattr(gallery_doc, 'address') and gallery_doc.address:
            address_doc = frappe.get_doc("Address", gallery_doc.address)
            location = f"{address_doc.city}, {address_doc.country}" if hasattr(address_doc, 'city') else str(gallery_doc.address)
    
    curator_name = ""
    if exhibition.curator:
        curator_doc = frappe.get_doc("Curator", exhibition.curator)
        curator_name = curator_doc.curator_name if hasattr(curator_doc, 'curator_name') else exhibition.curator
    
    photos = []
    for photo in exhibition.exhibition_photos:
        photos.append({
            "exhibition_photo": photo.exhibition_photo,
            "location": photo.location,
            "date": photo.date,
            "description": photo.description
        })
    
    return {
        "status": "success",
        "data": {
            "name": exhibition.name,
            "title": exhibition.title,
            "banner": exhibition.banner,
            "opening_date": exhibition.opening_date,
            "closing_date": exhibition.closing_date,
            "gallery": gallery_name,
            "location": location,
            "artists_statement": exhibition.artists_statement,
            "curators_statement": exhibition.curators_statement,
            "curator": curator_name,
            "photos": photos
        }
    }

@frappe.whitelist(allow_guest=True)
def get_reading_list_categories():
    """Return all reading list categories"""
    categories = frappe.get_all(
        "Reading List Category",
        fields=["name", "category_name"],
        order_by="category_name asc"
    )
    return {"status": "success", "data": [c["category_name"] for c in categories]}

@frappe.whitelist(allow_guest=True)
def get_reading_list(category=None, recent_only=None):
    """Return reading list entries, optionally filtered by category or recent (7 days)"""
    from datetime import datetime, timedelta
    
    # Handle string boolean from frontend
    is_recent = recent_only in [True, "true", "True", "1", 1]
    
    filters = {}
    if is_recent:
        seven_days_ago = datetime.now() - timedelta(days=7)
        filters["creation"] = [">=", seven_days_ago]
    elif category:
        filters["category"] = category
    
    entries = frappe.get_all(
        "Reading List Entry",
        filters=filters,
        fields=["name", "title", "author", "url", "category", "notes", "creation", "image"],
        order_by="creation desc" if is_recent else "modified desc"
    )
    
    for entry in entries:
        entry["tags"] = frappe.get_all(
            "Reading Tag",
            filters={"parent": entry["name"]},
            fields=["tag"],
            pluck="tag"
        )
    
    return {"status": "success", "data": entries}

@frappe.whitelist(allow_guest=True)
def get_aesthetic_good_categories():
    """Return all aesthetic good categories"""
    categories = frappe.get_all(
        "Aesthetic Good Category",
        fields=["name", "category_name"],
        order_by="category_name asc"
    )
    return {"status": "success", "data": [c["category_name"] for c in categories]}

@frappe.whitelist(allow_guest=True)
def get_aesthetic_goods(category=None):
    """Return aesthetic goods, optionally filtered by category"""
    filters = {}
    if category:
        filters["category"] = category
    
    goods = frappe.get_all(
        "Aesthetic Good",
        filters=filters,
        fields=["name", "title", "category", "description", "image", "brand"],
        order_by="category asc, title asc"
    )
    
    return {"status": "success", "data": goods}

@frappe.whitelist(allow_guest=True)
def get_talent_roles():
    """Return all talent roles"""
    roles = frappe.get_all(
        "Talent Role",
        fields=["name", "role_name"],
        order_by="role_name asc"
    )
    return {"status": "success", "data": [r["role_name"] for r in roles]}

@frappe.whitelist(allow_guest=True)
def get_talent(role=None):
    """Return talent entries, optionally filtered by role"""
    filters = {}
    if role:
        filters["role"] = role
    
    entries = frappe.get_all(
        "Talent Entry",
        filters=filters,
        fields=["name", "talent_name", "role", "website", "notable_work", "image"],
        order_by="talent_name asc"
    )
    
    for entry in entries:
        entry["tags"] = frappe.get_all(
            "Talent Tag",
            filters={"parent": entry["name"]},
            fields=["tag"],
            pluck="tag"
        )
    
    return {"status": "success", "data": entries}

@frappe.whitelist(allow_guest=True)
def get_newsletter_categories():
    """Return all newsletter categories"""
    categories = frappe.get_all(
        "Newsletter Category",
        fields=["name", "category_name"],
        order_by="category_name asc"
    )
    return {"status": "success", "data": [c["category_name"] for c in categories]}

@frappe.whitelist(allow_guest=True)
def get_newsletters(category=None):
    """Return newsletter entries, optionally filtered by category"""
    filters = {}
    if category:
        filters["category"] = category
    
    newsletters = frappe.get_all(
        "Newsletter Entry",
        filters=filters,
        fields=["name", "newsletter_name", "url", "description", "logo", "category"]
    )
    
    return {"status": "success", "data": newsletters}

@frappe.whitelist(allow_guest=True)
def get_podcast_categories():
    """Return all podcast categories"""
    categories = frappe.get_all(
        "Podcast Category",
        fields=["name", "category_name"],
        order_by="category_name asc"
    )
    return {"status": "success", "data": [c["category_name"] for c in categories]}

@frappe.whitelist(allow_guest=True)
def get_podcasts(category=None):
    """Return podcast entries, optionally filtered by category"""
    filters = {}
    if category:
        filters["category"] = category
    
    podcasts = frappe.get_all(
        "Podcast Entry",
        filters=filters,
        fields=["name", "podcast_name", "url", "description", "logo", "category"]
    )
    
    return {"status": "success", "data": podcasts}

@frappe.whitelist(allow_guest=True)
def check_user_access():
    """Check if current user has access to settings and editing"""
    if frappe.session.user == "Guest":
        return {"status": "success", "data": {
            "has_access": False, 
            "can_edit": False,
            "is_guest": True,
            "user": None,
            "full_name": None
        }}
    
    user_roles = frappe.get_roles(frappe.session.user)
    # Administrator role gives full access
    is_admin = "Administrator" in user_roles
    has_access = is_admin or any(role in user_roles for role in ["System Manager", "Website Manager"])
    can_edit = is_admin or "CV Editor" in user_roles
    
    user_image = frappe.db.get_value("User", frappe.session.user, "user_image")
    
    return {"status": "success", "data": {
        "has_access": has_access, 
        "can_edit": can_edit,
        "is_guest": False,
        "user": frappe.session.user,
        "full_name": frappe.db.get_value("User", frappe.session.user, "full_name"),
        "user_image": user_image
    }}

@frappe.whitelist(allow_guest=True)
def login(usr, pwd):
    """Login user and return session info"""
    from frappe.auth import LoginManager
    try:
        login_manager = LoginManager()
        login_manager.authenticate(user=usr, pwd=pwd)
        login_manager.post_login()
        
        user_roles = frappe.get_roles(frappe.session.user)
        can_edit = any(role in user_roles for role in ["Administrator", "CV Editor"])
        
        return {
            "status": "success",
            "data": {
                "user": frappe.session.user,
                "full_name": frappe.db.get_value("User", frappe.session.user, "full_name"),
                "can_edit": can_edit
            }
        }
    except frappe.AuthenticationError:
        return {"status": "error", "message": "Invalid credentials"}
    except Exception as e:
        return {"status": "error", "message": str(e)}

@frappe.whitelist()
def logout():
    """Logout current user"""
    frappe.local.login_manager.logout()
    return {"status": "success", "message": "Logged out successfully"}

@frappe.whitelist()
def purge_sample_data():
    """Remove all sample data (admin only)"""
    if not frappe.has_permission("Selfmade CV Settings", "write"):
        frappe.throw(_("Not permitted"), frappe.PermissionError)
    
    from selfmade_cv.install import purge_sample_data as do_purge
    do_purge()
    
    return {"status": "success", "message": "Sample data purged successfully"}

@frappe.whitelist()
def regenerate_sample_data():
    """Regenerate sample data (admin only)"""
    if not frappe.has_permission("Selfmade CV Settings", "write"):
        frappe.throw(_("Not permitted"), frappe.PermissionError)
    
    from selfmade_cv.install import seed_sample_data
    seed_sample_data()
    
    return {"status": "success", "message": "Sample data regenerated successfully"}

def check_cv_editor_permission():
    """Check if user has CV Editor or Administrator role"""
    if frappe.session.user == "Guest":
        frappe.throw(_("Not permitted"), frappe.PermissionError)
    user_roles = frappe.get_roles(frappe.session.user)
    if "Administrator" not in user_roles and "CV Editor" not in user_roles:
        frappe.throw(_("Not permitted"), frappe.PermissionError)

@frappe.whitelist()
def get_cv_site_settings():
    """Get all CV Site Settings for the settings page"""
    check_cv_editor_permission()
    
    settings = frappe.get_single("CV Site Settings")
    
    # Get social links
    social_links = []
    if settings.social_links:
        for link in settings.social_links:
            social_links.append({
                "idx": link.idx,
                "platform": link.platform,
                "url": link.url
            })
    
    # Get artists for dropdown (if selfmade_artist is installed)
    artists = []
    if frappe.db.exists("DocType", "Artist"):
        artists = frappe.get_all("Artist", fields=["name", "full_name"], order_by="full_name")
    
    # Get blog posts for featured post dropdown
    blog_posts = frappe.get_all("Blog Post", fields=["name", "title"], order_by="publish_date desc", limit=50)
    
    return {
        "status": "success",
        "data": {
            # Branding
            "site_path": settings.site_path,
            "favicon": settings.favicon,
            "header_logo": settings.header_logo,
            "header_logo_dark": settings.header_logo_dark,
            "sidebar_logo": settings.sidebar_logo,
            "sidebar_logo_dark": settings.sidebar_logo_dark,
            
            # Profile
            "profile_picture": settings.profile_picture,
            "profile_picture_dark": settings.profile_picture_dark,
            "owner_name": settings.owner_name,
            "slogan": settings.slogan,
            "email": settings.email,
            "calendly_url": settings.calendly_url,
            
            # Social Links
            "social_links": social_links,
            
            # Page Visibility
            "about_enabled": settings.about_enabled,
            "projects_enabled": settings.projects_enabled,
            "writing_enabled": settings.writing_enabled,
            "investments_enabled": settings.investments_enabled,
            "studio_enabled": settings.studio_enabled,
            "reading_enabled": settings.reading_enabled,
            "aesthetic_goods_enabled": settings.aesthetic_goods_enabled,
            "talent_enabled": settings.talent_enabled,
            "newsletters_enabled": settings.newsletters_enabled,
            "podcasts_enabled": settings.podcasts_enabled,
            
            # Page Intros
            "about_intro": settings.about_intro,
            "projects_intro": settings.projects_intro,
            "writing_intro": settings.writing_intro,
            "investments_intro": settings.investments_intro,
            "reading_intro": settings.reading_intro,
            "aesthetic_goods_intro": settings.aesthetic_goods_intro,
            "talent_intro": settings.talent_intro,
            "newsletters_intro": settings.newsletters_intro,
            "podcasts_intro": settings.podcasts_intro,
            
            # Homepage
            "homepage_tip": settings.homepage_tip,
            
            # Studio
            "studio_artist": settings.studio_artist,
            "studio_intro": settings.studio_intro,
            "studio_bio": settings.studio_bio,
            "studio_url": settings.studio_url,
            
            # Featured
            "featured_post": settings.featured_post,
            
            # Embeds
            "linkedin_embed_codes": settings.linkedin_embed_codes,
            "instagram_embed_codes": settings.instagram_embed_codes,
            
            # Dropdown options
            "artists": artists,
            "blog_posts": blog_posts
        }
    }

@frappe.whitelist()
def save_site_settings(field, value):
    """Save a single field to CV Site Settings"""
    check_cv_editor_permission()
    
    settings = frappe.get_single("CV Site Settings")
    if hasattr(settings, field):
        setattr(settings, field, value)
        settings.save(ignore_permissions=True)
        frappe.db.commit()
        return {"status": "success"}
    
    return {"status": "error", "message": f"Field {field} not found"}

@frappe.whitelist()
def save_update(idx, title=None, content=None, date=None, icon=None, url=None, is_external=None):
    """Save an update entry"""
    check_cv_editor_permission()
    
    settings = frappe.get_single("CV Site Settings")
    idx = int(idx)
    
    if idx < len(settings.update_order):
        update = settings.update_order[idx]
        if title is not None:
            update.title = title
        if content is not None:
            update.content = content
        if date is not None:
            update.date = date
        if icon is not None:
            update.icon = icon
        if url is not None:
            update.url = url
        if is_external is not None:
            update.is_external = is_external
        settings.save(ignore_permissions=True)
        frappe.db.commit()
        return {"status": "success"}
    
    return {"status": "error", "message": "Update not found"}

@frappe.whitelist()
def add_update(title, content, date=None, icon=None, url=None, is_external=0):
    """Add a new update entry"""
    check_cv_editor_permission()
    
    settings = frappe.get_single("CV Site Settings")
    settings.append("update_order", {
        "title": title,
        "content": content,
        "date": date or frappe.utils.today(),
        "icon": icon,
        "url": url,
        "is_external": is_external
    })
    settings.save(ignore_permissions=True)
    frappe.db.commit()
    
    return {"status": "success"}

@frappe.whitelist()
def delete_update(idx):
    """Delete an update entry"""
    check_cv_editor_permission()
    
    settings = frappe.get_single("CV Site Settings")
    idx = int(idx)
    
    if idx < len(settings.update_order):
        settings.update_order.remove(settings.update_order[idx])
        settings.save(ignore_permissions=True)
        frappe.db.commit()
        return {"status": "success"}
    
    return {"status": "error", "message": "Update not found"}

@frappe.whitelist()
def save_career(name, **kwargs):
    """Save career experience"""
    check_cv_editor_permission()
    
    doc = frappe.get_doc("Career Experience", name)
    for field, value in kwargs.items():
        if hasattr(doc, field):
            setattr(doc, field, value)
    doc.save(ignore_permissions=True)
    frappe.db.commit()
    
    return {"status": "success"}

@frappe.whitelist()
def save_education(name, **kwargs):
    """Save education entry"""
    check_cv_editor_permission()
    
    doc = frappe.get_doc("Education Entry", name)
    for field, value in kwargs.items():
        if hasattr(doc, field):
            setattr(doc, field, value)
    doc.save(ignore_permissions=True)
    frappe.db.commit()
    
    return {"status": "success"}

@frappe.whitelist()
def save_project(name, **kwargs):
    """Save project"""
    check_cv_editor_permission()
    
    doc = frappe.get_doc("CV Project", name)
    for field, value in kwargs.items():
        if hasattr(doc, field):
            setattr(doc, field, value)
    doc.save(ignore_permissions=True)
    frappe.db.commit()
    
    return {"status": "success"}

@frappe.whitelist()
def save_blog_post(name, **kwargs):
    """Save blog post"""
    check_cv_editor_permission()
    
    doc = frappe.get_doc("Blog Post", name)
    for field, value in kwargs.items():
        if hasattr(doc, field):
            setattr(doc, field, value)
    doc.save(ignore_permissions=True)
    frappe.db.commit()
    
    return {"status": "success"}

@frappe.whitelist()
def add_career(**kwargs):
    """Add a new career experience"""
    check_cv_editor_permission()
    
    doc = frappe.new_doc("Career Experience")
    for field, value in kwargs.items():
        if hasattr(doc, field):
            setattr(doc, field, value)
    doc.insert(ignore_permissions=True)
    frappe.db.commit()
    
    return {"status": "success", "name": doc.name}

@frappe.whitelist()
def delete_career(name):
    """Delete a career experience"""
    check_cv_editor_permission()
    
    frappe.delete_doc("Career Experience", name, ignore_permissions=True)
    frappe.db.commit()
    
    return {"status": "success"}

@frappe.whitelist()
def add_education(**kwargs):
    """Add a new education entry"""
    check_cv_editor_permission()
    
    doc = frappe.new_doc("Education Entry")
    for field, value in kwargs.items():
        if hasattr(doc, field):
            setattr(doc, field, value)
    doc.insert(ignore_permissions=True)
    frappe.db.commit()
    
    return {"status": "success", "name": doc.name}

@frappe.whitelist()
def delete_education(name):
    """Delete an education entry"""
    check_cv_editor_permission()
    
    frappe.delete_doc("Education Entry", name, ignore_permissions=True)
    frappe.db.commit()
    
    return {"status": "success"}

# Project CRUD
@frappe.whitelist()
def add_project(**kwargs):
    """Add a new project"""
    check_cv_editor_permission()
    
    doc = frappe.new_doc("CV Project")
    for field, value in kwargs.items():
        if hasattr(doc, field):
            setattr(doc, field, value)
    doc.insert(ignore_permissions=True)
    frappe.db.commit()
    
    return {"status": "success", "name": doc.name}

@frappe.whitelist()
def delete_project(name):
    """Delete a project"""
    check_cv_editor_permission()
    
    frappe.delete_doc("CV Project", name, ignore_permissions=True)
    frappe.db.commit()
    
    return {"status": "success"}

# Blog Post CRUD
@frappe.whitelist()
def add_blog_post(**kwargs):
    """Add a new blog post"""
    check_cv_editor_permission()
    
    doc = frappe.new_doc("Blog Post")
    for field, value in kwargs.items():
        if hasattr(doc, field):
            setattr(doc, field, value)
    doc.insert(ignore_permissions=True)
    frappe.db.commit()
    
    return {"status": "success", "name": doc.name}

@frappe.whitelist()
def delete_blog_post(name):
    """Delete a blog post"""
    check_cv_editor_permission()
    
    frappe.delete_doc("Blog Post", name, ignore_permissions=True)
    frappe.db.commit()
    
    return {"status": "success"}

# Investment CRUD
@frappe.whitelist()
def save_investment(name, **kwargs):
    """Save investment"""
    check_cv_editor_permission()
    
    doc = frappe.get_doc("Investment", name)
    for field, value in kwargs.items():
        if hasattr(doc, field):
            setattr(doc, field, value)
    doc.save(ignore_permissions=True)
    frappe.db.commit()
    
    return {"status": "success"}

@frappe.whitelist()
def add_investment(**kwargs):
    """Add a new investment"""
    check_cv_editor_permission()
    
    doc = frappe.new_doc("Investment")
    for field, value in kwargs.items():
        if hasattr(doc, field):
            setattr(doc, field, value)
    doc.insert(ignore_permissions=True)
    frappe.db.commit()
    
    return {"status": "success", "name": doc.name}

@frappe.whitelist()
def delete_investment(name):
    """Delete an investment"""
    check_cv_editor_permission()
    
    frappe.delete_doc("Investment", name, ignore_permissions=True)
    frappe.db.commit()
    
    return {"status": "success"}

# Reading List CRUD
@frappe.whitelist()
def save_reading_list_entry(name, **kwargs):
    """Save reading list entry"""
    check_cv_editor_permission()
    
    doc = frappe.get_doc("Reading List Entry", name)
    for field, value in kwargs.items():
        if hasattr(doc, field):
            setattr(doc, field, value)
    doc.save(ignore_permissions=True)
    frappe.db.commit()
    
    return {"status": "success"}

@frappe.whitelist()
def add_reading_list_entry(**kwargs):
    """Add a new reading list entry"""
    check_cv_editor_permission()
    
    doc = frappe.new_doc("Reading List Entry")
    for field, value in kwargs.items():
        if hasattr(doc, field):
            setattr(doc, field, value)
    doc.insert(ignore_permissions=True)
    frappe.db.commit()
    
    return {"status": "success", "name": doc.name}

@frappe.whitelist()
def delete_reading_list_entry(name):
    """Delete a reading list entry"""
    check_cv_editor_permission()
    
    frappe.delete_doc("Reading List Entry", name, ignore_permissions=True)
    frappe.db.commit()
    
    return {"status": "success"}

# Newsletter CRUD
@frappe.whitelist()
def save_newsletter(name, **kwargs):
    """Save newsletter entry"""
    check_cv_editor_permission()
    
    doc = frappe.get_doc("Newsletter Entry", name)
    for field, value in kwargs.items():
        if hasattr(doc, field):
            setattr(doc, field, value)
    doc.save(ignore_permissions=True)
    frappe.db.commit()
    
    return {"status": "success"}

@frappe.whitelist()
def add_newsletter(**kwargs):
    """Add a new newsletter entry"""
    check_cv_editor_permission()
    
    doc = frappe.new_doc("Newsletter Entry")
    for field, value in kwargs.items():
        if hasattr(doc, field):
            setattr(doc, field, value)
    doc.insert(ignore_permissions=True)
    frappe.db.commit()
    
    return {"status": "success", "name": doc.name}

@frappe.whitelist()
def delete_newsletter(name):
    """Delete a newsletter entry"""
    check_cv_editor_permission()
    
    frappe.delete_doc("Newsletter Entry", name, ignore_permissions=True)
    frappe.db.commit()
    
    return {"status": "success"}

# Podcast CRUD
@frappe.whitelist()
def save_podcast(name, **kwargs):
    """Save podcast entry"""
    check_cv_editor_permission()
    
    doc = frappe.get_doc("Podcast Entry", name)
    for field, value in kwargs.items():
        if hasattr(doc, field):
            setattr(doc, field, value)
    doc.save(ignore_permissions=True)
    frappe.db.commit()
    
    return {"status": "success"}

@frappe.whitelist()
def add_podcast(**kwargs):
    """Add a new podcast entry"""
    check_cv_editor_permission()
    
    doc = frappe.new_doc("Podcast Entry")
    for field, value in kwargs.items():
        if hasattr(doc, field):
            setattr(doc, field, value)
    doc.insert(ignore_permissions=True)
    frappe.db.commit()
    
    return {"status": "success", "name": doc.name}

@frappe.whitelist()
def delete_podcast(name):
    """Delete a podcast entry"""
    check_cv_editor_permission()
    
    frappe.delete_doc("Podcast Entry", name, ignore_permissions=True)
    frappe.db.commit()
    
    return {"status": "success"}
