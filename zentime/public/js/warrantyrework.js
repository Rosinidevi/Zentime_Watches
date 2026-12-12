frappe.ui.form.on('Warranty Rework',{
    refresh(frm){
        if(frm.doc.docstatus==1&&frm.doc.rework_status=="Completed"){
            frm.add_custom_button('Create Delivery Note', () => {
                frappe.new_doc('Delivery Note' , {
                    customer: frm.doc.customer,
                    custom_warranty_rework: frm.doc.name,
                    items: [{item_code: frm.doc.item_code, qty: 1, rate:0}]
                });
            });
        }
    }
});



