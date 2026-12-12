
frappe.ui.form.on('Warranty Service Order', {
    refresh(frm) {
        if (!frm.is_new() && frm.doc.service_decision === "Repair") {
            frm.add_custom_button(__('Rework'), function() {
                frappe.new_doc('Warranty Rework', {
                    warranty_service_order: frm.doc.name,
                    warranty_claim: frm.doc.warranty_claim,
                    customer: frm.doc.customer,
                    item_code: frm.doc.item_code,
                    serial_no: frm.doc.serial_no
                })
            });

        }
        else{
            //sam
            if (!frm.is_new() && frm.doc.service_decision === "Replace"&& frm.doc.docstatus==1 ){
                frm.add_custom_button('Replace', function(){
                frappe.msgprint("Make a Replacement...")
                frappe.new_doc('Delivery Note', {
                    customer: frm.doc.customer,
                    items: [{item_code: frm.doc.item_code, qty: 1, rate: 0, amount: 0}]
                })
            })
            }

        }
    }
});



