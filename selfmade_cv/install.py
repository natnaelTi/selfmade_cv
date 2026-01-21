import frappe
from frappe import _

def after_install():
    """Run after app installation"""
    create_cv_editor_role()
    try:
        settings = frappe.get_single("Selfmade CV Settings")
        if settings.load_sample_data:
            seed_sample_data()
    except Exception:
        seed_sample_data()

def create_cv_editor_role():
    """Create CV Editor role if it doesn't exist"""
    if not frappe.db.exists("Role", "CV Editor"):
        role = frappe.new_doc("Role")
        role.role_name = "CV Editor"
        role.desk_access = 1
        role.insert(ignore_permissions=True)
        frappe.db.commit()

def seed_sample_data():
    """Seed the database with sample data"""
    purge_sample_data()
    
    create_site_settings()
    create_projects()
    create_blog_posts()
    create_investments()
    create_boutique_items()
    create_reading_list()
    create_aesthetic_goods()
    create_talent()
    create_newsletters()
    create_podcasts()
    create_career_experiences()
    
    frappe.db.commit()

def purge_sample_data():
    """Remove all sample data from the database"""
    doctypes = [
        "CV Project", "Blog Post", "Investment", "Boutique Item",
        "Reading List Entry", "Aesthetic Good", "Talent Entry",
        "Newsletter Entry", "Podcast Entry", "Career Experience"
    ]
    
    for dt in doctypes:
        try:
            frappe.db.delete(dt)
        except Exception:
            pass
    
    try:
        settings = frappe.get_single("CV Site Settings")
        settings.slogan = ""
        settings.about_intro = ""
        settings.owner_name = ""
        settings.update_order = []
        settings.homepage_sections = []
        settings.save(ignore_permissions=True)
    except Exception:
        pass
    
    frappe.db.commit()

def create_site_settings():
    settings = frappe.get_single("CV Site Settings")
    settings.owner_name = "Samuel Johnson"
    settings.slogan = "Building beautiful products at the intersection of design and technology"
    settings.email = "hello@sj.land"
    settings.calendly_url = "https://calendly.com/sjohnson"
    settings.linkedin_url = "https://linkedin.com/in/sjohnson"
    settings.instagram_url = "https://instagram.com/sjohnson"
    settings.twitter_url = "https://twitter.com/sjohnson"
    settings.profile_picture = "/assets/selfmade_cv/images/placeholder-profile.jpg"
    
    settings.about_intro = """I'm a product designer and engineer based in San Francisco. Currently leading design at Coinbase Institutional. Previously, I founded Compound Planning (acquired by Coinbase).

I'm passionate about creating tools that empower people to make better financial decisions. When I'm not designing, you can find me exploring new technologies, reading, or enjoying good coffee."""

    settings.homepage_tip = "Below are some tips to help you navigate my website."
    
    # Homepage sections
    homepage_sections = [
        {"section_column": "1", "section_row": "1", "content_text": "Use keyboard shortcuts 1-9 to navigate quickly between pages.", "link_text": "", "link_url": "", "is_external_link": 0},
        {"section_column": "1", "section_row": "2", "content_text": "Check out my latest thoughts on building products.", "link_text": "Read the blog", "link_url": "/writing", "is_external_link": 0},
        {"section_column": "2", "section_row": "1", "content_text": "I'm Sam, a designer who loves building things. Learn more about my journey.", "link_text": "About me", "link_url": "/about", "is_external_link": 0},
        {"section_column": "2", "section_row": "2", "content_text": "I love meeting new people and exploring collaborations.", "link_text": "Book a call", "link_url": "https://calendly.com/sjohnson", "is_external_link": 1},
        {"section_column": "3", "section_row": "1", "content_text": "Discover curated resources I've collected over the years.", "link_text": "Reading list", "link_url": "/reading", "is_external_link": 0},
        {"section_column": "3", "section_row": "2", "content_text": "Browse my collection of digital goods and wallpapers.", "link_text": "Visit boutique", "link_url": "/boutique", "is_external_link": 0},
    ]
    
    settings.homepage_sections = []
    for section in homepage_sections:
        settings.append("homepage_sections", section)
    
    # Updates
    updates_data = [
        {"title": "Joined Coinbase Institutional", "content": "Leading product design for institutional trading and custody products.", "date": "2024-01-15"},
        {"title": "Compound Planning acquired by Coinbase", "content": "Excited to join forces with Coinbase to bring better financial planning tools.", "date": "2023-06-01"},
        {"title": "Launched Magik", "content": "A Chrome extension that brings AI-powered automation to your browser.", "date": "2023-03-10"},
        {"title": "Released Orbit", "content": "Personal CRM to help you stay connected with the people who matter.", "date": "2022-11-20"},
    ]
    
    settings.update_order = []
    for update in updates_data:
        settings.append("update_order", update)
    
    settings.save(ignore_permissions=True)

def create_career_experiences():
    experiences = [
        {
            "company": "Coinbase",
            "role": "Head of Design, Institutional",
            "start_date": "2023-06-01",
            "is_current": 1,
            "location": "San Francisco, CA",
            "summary": "Leading product design for Coinbase's institutional trading and custody products, serving hedge funds, family offices, and financial institutions.",
            "responsibilities": "• Lead a team of 8 product designers\n• Define design strategy for institutional products\n• Collaborate with engineering and product leadership",
            "achievements": "• Redesigned the Prime trading interface\n• Improved user satisfaction by 40%\n• Launched custody solution for enterprise clients",
            "contributions": "• Established design system for institutional products\n• Mentored junior designers\n• Contributed to company-wide design standards",
            "company_url": "https://coinbase.com"
        },
        {
            "company": "Compound Planning",
            "role": "Founder & CEO",
            "start_date": "2019-01-01",
            "end_date": "2023-05-31",
            "is_current": 0,
            "location": "San Francisco, CA",
            "summary": "Founded and led a financial planning platform for tech professionals, helping them optimize equity compensation and make smarter financial decisions.",
            "responsibilities": "• Product vision and strategy\n• Fundraising and investor relations\n• Team building and culture",
            "achievements": "• Raised $12M in funding\n• Grew to 50,000 users\n• Successfully acquired by Coinbase",
            "contributions": "• Pioneered equity compensation planning tools\n• Built a world-class product and engineering team",
            "company_url": "https://withcompound.com"
        },
        {
            "company": "Stripe",
            "role": "Senior Product Designer",
            "start_date": "2016-03-01",
            "end_date": "2018-12-31",
            "is_current": 0,
            "location": "San Francisco, CA",
            "summary": "Designed core payment infrastructure products and developer tools at Stripe.",
            "responsibilities": "• Designed payment flows and checkout experiences\n• Created developer documentation and tools\n• Collaborated with engineering on API design",
            "achievements": "• Redesigned Stripe Checkout\n• Improved conversion rates by 25%",
            "company_url": "https://stripe.com"
        }
    ]
    
    for exp in experiences:
        doc = frappe.new_doc("Career Experience")
        for key, value in exp.items():
            setattr(doc, key, value)
        doc.insert(ignore_permissions=True)

def create_projects():
    projects = [
        {
            "title": "Magik",
            "slug": "magik",
            "date": "2023-03-10",
            "category": "Chrome Extension",
            "description": "AI-powered browser automation. Magik lets you automate repetitive tasks in your browser using natural language commands.",
            "link": "https://magik.ai",
            "tags": [{"tag_name": "AI"}, {"tag_name": "Chrome Extension"}, {"tag_name": "Automation"}]
        },
        {
            "title": "Orbit",
            "slug": "orbit",
            "date": "2022-11-20",
            "category": "Side Project",
            "description": "Personal CRM for maintaining relationships. Keep track of the people in your life and never let important connections fade.",
            "link": "https://orbit.love",
            "tags": [{"tag_name": "Productivity"}, {"tag_name": "CRM"}]
        },
        {
            "title": "Compound Planning",
            "slug": "compound-planning",
            "date": "2021-01-15",
            "category": "Fintech",
            "description": "Financial planning platform for modern professionals. Visualize your financial future and optimize equity compensation.",
            "link": "https://withcompound.com",
            "tags": [{"tag_name": "Fintech"}, {"tag_name": "SaaS"}]
        },
        {
            "title": "Gesture Map",
            "slug": "gesture-map",
            "date": "2020-05-01",
            "category": "Side Project",
            "description": "Navigate Google Maps using hand gestures. A fun experiment in computer vision for hands-free navigation.",
            "link": "https://github.com/sj/gesture-map",
            "tags": [{"tag_name": "Computer Vision"}, {"tag_name": "Experiment"}]
        }
    ]
    
    for project_data in projects:
        doc = frappe.new_doc("CV Project")
        doc.title = project_data["title"]
        doc.slug = project_data["slug"]
        doc.date = project_data["date"]
        doc.category = project_data["category"]
        doc.description = project_data["description"]
        doc.link = project_data["link"]
        for tag in project_data["tags"]:
            doc.append("tags", tag)
        doc.insert(ignore_permissions=True)

def create_blog_posts():
    posts = [
        {
            "title": "The Long Game: Choose a Career That Brings Lasting Joy",
            "slug": "the-long-game",
            "publish_date": "2024-01-10",
            "summary": "Reflections on building a career that compounds over time.",
            "content": """# The Long Game

When I started my career, I was obsessed with short-term wins. It took years to realize this approach was flawed.

## The Problem with Short-Term Thinking

Short-term optimization often comes at the cost of long-term fulfillment.

### What I Learned

1. **Skills compound** - Every skill makes the next easier to acquire
2. **Relationships matter** - People you work with become your network
3. **Curiosity beats credentials** - Following genuine interests leads to better outcomes"""
        },
        {
            "title": "Building in Public: Lessons from Launching Side Projects",
            "slug": "building-in-public",
            "publish_date": "2023-09-15",
            "summary": "What I learned from sharing my work openly.",
            "content": """# Building in Public

For years, I built things in secret. Then I started building in public, and everything changed.

## Why Build in Public?

1. **Accountability** - Sharing goals means you follow through
2. **Feedback** - Real users give insights you'd never discover alone
3. **Community** - You attract people who share your interests"""
        }
    ]
    
    for post_data in posts:
        doc = frappe.new_doc("Blog Post")
        for key, value in post_data.items():
            setattr(doc, key, value)
        doc.insert(ignore_permissions=True)

def create_investments():
    investments = [
        {"title": "Agora", "type": "Private", "description": "Real-time engagement platform"},
        {"title": "Replit", "type": "Private", "description": "Browser-based IDE"},
        {"title": "Mercury", "type": "Private", "description": "Banking for startups"},
        {"title": "Linear", "type": "Private", "description": "Issue tracking for teams"},
        {"title": "Ethereum", "type": "Public", "description": "Decentralized computing"},
        {"title": "Solana", "type": "Public", "description": "High-performance blockchain"},
    ]
    
    for inv_data in investments:
        doc = frappe.new_doc("Investment")
        for key, value in inv_data.items():
            setattr(doc, key, value)
        doc.insert(ignore_permissions=True)

def create_boutique_items():
    items = [
        {"title": "Minimal Desktop Wallpaper", "sku": "WALL-001", "description": "Clean, minimal wallpaper. 4K resolution."},
        {"title": "Gradient Collection", "sku": "WALL-002", "description": "Beautiful gradient wallpapers."},
    ]
    
    for item_data in items:
        doc = frappe.new_doc("Boutique Item")
        for key, value in item_data.items():
            setattr(doc, key, value)
        doc.insert(ignore_permissions=True)

def create_reading_list():
    entries = [
        {"title": "The Mythical Man-Month", "url": "https://amzn.to/example1", "category": "Tech", "notes": "Classic software essays.", "tags": [{"tag": "Engineering"}]},
        {"title": "Zero to One", "url": "https://amzn.to/example2", "category": "Business & Finance", "notes": "Peter Thiel on startups.", "tags": [{"tag": "Startups"}]},
    ]
    
    for entry_data in entries:
        doc = frappe.new_doc("Reading List Entry")
        doc.title = entry_data["title"]
        doc.url = entry_data["url"]
        doc.category = entry_data["category"]
        doc.notes = entry_data.get("notes", "")
        for tag in entry_data.get("tags", []):
            doc.append("tags", tag)
        doc.insert(ignore_permissions=True)

def create_aesthetic_goods():
    goods = [
        {"title": "Apple Studio Display", "category": "Tech", "brand": "Apple", "description": "27-inch 5K Retina display."},
        {"title": "Herman Miller Aeron", "category": "Workspace", "brand": "Herman Miller", "description": "Ergonomic office chair."},
    ]
    
    for good_data in goods:
        doc = frappe.new_doc("Aesthetic Good")
        for key, value in good_data.items():
            setattr(doc, key, value)
        doc.insert(ignore_permissions=True)

def create_talent():
    entries = [
        {"talent_name": "Rasmus Andersson", "role": "Design Engineer", "website": "https://rsms.me", "notable_work": "Inter typeface, Figma", "tags": [{"tag": "Typography"}]},
        {"talent_name": "Linear", "role": "Product", "website": "https://linear.app", "notable_work": "Issue tracking reimagined", "tags": [{"tag": "SaaS"}]},
    ]
    
    for entry_data in entries:
        doc = frappe.new_doc("Talent Entry")
        doc.talent_name = entry_data["talent_name"]
        doc.role = entry_data["role"]
        doc.website = entry_data["website"]
        doc.notable_work = entry_data.get("notable_work", "")
        for tag in entry_data.get("tags", []):
            doc.append("tags", tag)
        doc.insert(ignore_permissions=True)

def create_newsletters():
    newsletters = [
        {"newsletter_name": "Dense Discovery", "url": "https://densediscovery.com", "description": "Weekly design, tech, and culture."},
        {"newsletter_name": "Stratechery", "url": "https://stratechery.com", "description": "Business and tech strategy."},
    ]
    
    for nl_data in newsletters:
        doc = frappe.new_doc("Newsletter Entry")
        for key, value in nl_data.items():
            setattr(doc, key, value)
        doc.insert(ignore_permissions=True)

def create_podcasts():
    podcasts = [
        {"podcast_name": "Acquired", "url": "https://acquired.fm", "description": "Deep dives into company histories."},
        {"podcast_name": "Lenny's Podcast", "url": "https://lennyspodcast.com", "description": "Product and growth advice."},
    ]
    
    for pod_data in podcasts:
        doc = frappe.new_doc("Podcast Entry")
        for key, value in pod_data.items():
            setattr(doc, key, value)
        doc.insert(ignore_permissions=True)
