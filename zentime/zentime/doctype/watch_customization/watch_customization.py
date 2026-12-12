import frappe
from frappe.model.document import Document
from frappe.utils import flt
from erpnext.controllers.website_list_for_contact import get_parents_for_user
class WatchCustomization(Document):
    def before_validate(self):
        # if frappe.session.user == "Guest":
        #     frappe.throw("Please login")
        if frappe.db.get_value("User", frappe.session.user,"user_type") == "Website User":
            customers = list(set(get_parents_for_user("Customer")))
            if len(customers) != 1 or not self.is_new():
                frappe.throw("Invalid customer request")
            self.customer = customers[0]
            self.watch_base_price = 0
            self.watch_design_cost = 0
            self.engraving_cost = 0
            self.packaging_cost = 0
    def get_services(self):
        return [(self.watch_design_customization,"WATCH-CUSTOMIZE", self.watch_design_cost),(self.engraving, "WATCH-ENGRAVING", self.engraving_cost), (self.packaging_customization,"WATCH-PACKAGING", self.packaging_cost)]
    def validate(self):
        self.total_customization_cost = sum(flt(cost) for selected, item, cost in self.get_services() if selected)
    @frappe.whitelist(methods=["POST"])
    def create_quotation(self):
        if self.docstatus != 1:
            frappe.throw("Submit the document first")
        q = frappe.new_doc("Quotation")
        q.quotation_to = "Customer"
        q.party_name = self.customer
        q.company = "Zentime Watches"
        q.ignore_pricing_rule = 1
        q.custom_watch_customization = self.name
        items = [(1, self.watch_item, self.watch_base_price)] + self.get_services()
        for selected, item, cost in items:
            if selected:
                q.append("items", {"item_code": item,"qty": 1,"rate": flt(cost),"price_list_rate": flt(cost)})
        q.insert()
        return q.name