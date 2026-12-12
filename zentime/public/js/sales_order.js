frappe.ui.form.on("Sales Order", {
    refresh(frm) {
        if (frm.is_new() || frm.doc.docstatus !== 0 ||!frm.doc.custom_required_advance) return;
        frm.add_custom_button("Make Advance Payment", async () => {
            if (frm.is_dirty())
                return frappe.msgprint("Save the Sales Order first.");
            let { message } = await frappe.call(
                "zentime.overrides.advance_payment.get_advance_details",
                { sales_order: frm.doc.name }
            );
            if (message.pending <= 0)
                return frappe.msgprint("Advance already received.");
            frappe.new_doc("Payment Entry", {
                payment_type: "Receive",
                party_type: "Customer",
                party: frm.doc.customer,
                company: frm.doc.company
            }, doc => {
                doc.custom_advance_payment_order = frm.doc.name;
                doc.paid_amount = doc.received_amount = message.pending;
            });
        });
    }
});
