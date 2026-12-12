import frappe
frappe.utils.logger.set_log_level("INFO")
watch_logger = frappe.logger("watch_customization",allow_site=True)
warranty_logger = frappe.logger("warranty_claim",allow_site=True)

def log_watch_customization(doc, method):
    watch_logger.info(f"Action: {method} | Document: {doc.name} | User: {frappe.session.user}")

def log_warranty_claim(doc, method):
    warranty_logger.info(
        f"Action: {method} | Document: {doc.name} | User: {frappe.session.user}"
    )