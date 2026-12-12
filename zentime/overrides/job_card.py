import frappe
@frappe.whitelist()
def validate_downtime(doc, method):
    downtime_entries = frappe.get_all("Downtime Entry",
        filters={"from_time": ["<", doc.expected_end_date], "to_time": [">", doc.expected_start_date],"docstatus": ["!=", 2]},
        fields=["workstation", "operator"]
    )
    for d in downtime_entries:
        if d.workstation == doc.workstation:
            frappe.throw("Workstation is under downtime.")
        # if d.operator and d.operator in [row.employee for row in doc.employee]:
        #     frappe.throw("Employee is under downtime.")

