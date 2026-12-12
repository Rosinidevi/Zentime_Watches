
frappe.ui.form.on("Watch Customization", {
    refresh(frm) {
        if (frm.doc.docstatus === 1) {
            frm.add_custom_button("Create Quotation", () => {
                frm.call("create_quotation").then(r => {
                    frappe.set_route("Form", "Quotation", r.message);
                });
            });
        }
    },
    watch_design_cost: calculate_total,
    engraving_cost: calculate_total,
    packaging_cost: calculate_total,
    watch_base_price: calculate_total,
    details: calculate_total,
    watch_design_customization: calculate_total,
    engraving: calculate_total,
    packaging_customization: calculate_total
});
function calculate_total(frm) {
    frm.set_value("total_customization_cost",(frm.doc.watch_design_customization ? flt(frm.doc.watch_design_cost) : 0) + 
    (frm.doc.engraving ? flt(frm.doc.engraving_cost) : 0) +(frm.doc.packaging_customization ? flt(frm.doc.packaging_cost) : 0) + (frm.doc.details ? flt(frm.doc.watch_base_price) : 0));
}
