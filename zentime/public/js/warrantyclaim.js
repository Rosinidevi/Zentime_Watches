frappe.ui.form.on('Warranty Claim', {
	refresh(frm) {
		frm.add_custom_button('Service Order', () =>{
            if(frm.doc.workflow_state=="Approved"){
                frappe.msgprint("Create Warranty service order!")
                frappe.new_doc('Warranty Service Order',{
                    warranty_claim: frm.doc.name,
                    customer: frm.doc.customer,
                    item_code: frm.doc.item_code,
                    serial_no: frm.doc.serial_no,
                    
                });
            }
            else{
                frappe.msgprint("Warranty Manager want to APPROVE!")
            }
            
        });
	}
});


