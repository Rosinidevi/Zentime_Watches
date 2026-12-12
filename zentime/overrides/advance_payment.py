import frappe
from frappe.utils import flt
def calculate_advance(doc, method=None):
    settings = frappe.get_single("Advance Payment Settings")
    if not 0 < settings.advance_percentage <= 100:
        frappe.throw("Enter a valid advance percentage")
    doc.custom_required_advance = 0
    if doc.custom_is_customized or doc.total_qty > settings.bulk_quantity_limit:
        doc.custom_required_advance = flt(
            (doc.rounded_total or doc.grand_total)
            * settings.advance_percentage / 100, 2
        )
def get_paid(doc):
    return flt(sum(frappe.get_all(
        "Payment Entry",
        filters={
            "custom_advance_payment_order": doc.name,
            "party_type": "Customer",
            "party": doc.customer,
            "company": doc.company,
            "payment_type": "Receive",
            "paid_from_account_currency": doc.currency,
            "paid_to_account_currency": doc.currency,
            "docstatus": 1
        },
        pluck="unallocated_amount"
    )), 2)
def validate_advance(doc, method=None):
    calculate_advance(doc)
    pending = flt(doc.custom_required_advance - get_paid(doc), 2)
    if pending > 0:
        frappe.throw(f"Please collect ₹{pending:.2f} advance before submitting")
@frappe.whitelist()
def get_advance_details(sales_order):
    doc = frappe.get_doc("Sales Order", sales_order)
    doc.check_permission("read")

    calculate_advance(doc)
    paid = get_paid(doc)

    return {
        "required": doc.custom_required_advance,
        "paid": paid,
        "pending": max(0, flt(doc.custom_required_advance - paid, 2))
    }