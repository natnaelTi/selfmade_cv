import frappe
from frappe.model.document import Document

class SelfmadeCVSettings(Document):
    @frappe.whitelist()
    def regenerate_sample_data(self):
        from selfmade_cv.install import seed_sample_data
        seed_sample_data()
        frappe.msgprint("Sample data regenerated successfully!")
    
    @frappe.whitelist()
    def purge_sample_data(self):
        from selfmade_cv.install import purge_sample_data
        purge_sample_data()
        frappe.msgprint("Sample data purged successfully!")
