import frappe
import re

def make_project_files_public(doc, method):
    """Make all files referenced in CV Project description public"""
    if not doc.description:
        return
    
    # Find all file URLs in the description (images and videos)
    # Matches /files/filename and /private/files/filename patterns
    file_patterns = [
        r'/files/([^"\s\)<>]+)',
        r'/private/files/([^"\s\)<>]+)'
    ]
    
    all_files = set()
    for pattern in file_patterns:
        matches = re.findall(pattern, doc.description)
        all_files.update(matches)
    
    # Also check cover_image
    if doc.cover_image:
        # Extract filename from path
        if '/files/' in doc.cover_image:
            filename = doc.cover_image.split('/files/')[-1]
            all_files.add(filename)
    
    # Make each file public
    for filename in all_files:
        make_file_public(filename)

def make_file_public(filename):
    """Make a file public by setting is_private = 0"""
    try:
        # Try to find the file by file_name
        file_doc = frappe.db.get_value(
            "File",
            {"file_name": filename},
            ["name", "is_private", "file_url"],
            as_dict=True
        )
        
        if not file_doc:
            # Try by file_url
            file_doc = frappe.db.get_value(
                "File",
                {"file_url": ["like", f"%{filename}"]},
                ["name", "is_private", "file_url"],
                as_dict=True
            )
        
        if file_doc and file_doc.is_private:
            frappe.db.set_value("File", file_doc.name, "is_private", 0)
            
            # Update file_url if it was in private folder
            if file_doc.file_url and '/private/files/' in file_doc.file_url:
                new_url = file_doc.file_url.replace('/private/files/', '/files/')
                frappe.db.set_value("File", file_doc.name, "file_url", new_url)
                
    except Exception as e:
        frappe.log_error(f"Error making file public: {filename} - {str(e)}")
