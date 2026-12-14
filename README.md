## Business Overview

Zentime Watches is a watch manufacturing and selling business that offers men's, women's, and customized watches. The company manufactures brass bezels in-house and purchases other watch components from suppliers. These components are assembled, quality-checked, packaged and delivered to customers.The company also provides warranty, repair and replacement services. All business operations, including purchasing, manufacturing, inventory, sales, Asset and accounting, are managed using ERPNext, with additional customizations developed using the Frappe Framework to meet specific business requirements.

**Manufacturing Reference(Watch):** [Watch Manufacturing Process – Business Case Analysis](https://www.scribd.com/document/470881390/Watch-Manufacturing-Process-Business-Case-Analysis-India-20012012)
# Zentime Watches – ERPNext Customizations

## 1. Watch Customization

This customization allows customers to personalize their watches by selecting different design, engraving and packaging options. The customization cost is automatically calculated, and the order follows the standard ERPNext sales and manufacturing process.

- **Watch Customization** – Created a custom DocType with three customization options:
  - Watch Design Customization
  - Engraving
  - Packaging Customization
- **Watch Customization** – Implemented automatic cost calculation based on the selected customization options and their combinations.
- **Watch Customization** – Added a Create Quotation button using Python controller logic.
- **Quotation** – Automatically fetched customer details, watch details and customization charges.
- **Quotation** – Added each customization as a separate non-stock service item with its respective price.
- **Sales Order** – Added an Is Customized checkbox to identify customized watch orders.
- **Work Order, Job Card, Delivery Note and Sales Invoice** – Followed the standard ERPNext manufacturing, delivery and invoicing process.

## 2. Advance Payment, Receipt, Work Start and Delivery Control

Since customized watches are manufactured according to individual customer requirements, they cannot easily be sold to another customer if the order is cancelled. This customization ensures that the required advance payment is received before confirming the order.

- **Advance Payment Settings** – Created a Single DocType to configure the advance payment percentage and bulk order quantity limit.
- **Sales Order** – Implemented automatic advance payment calculation for:
  - Customized watch orders.
  - Bulk orders exceeding 30 units.
- **Sales Order** – Added a Make Advance Payment button for eligible draft orders.
- **Payment Entry** – Linked the advance payment to the respective Sales Order.
- **Sales Order** – Added server-side validation to prevent submission until the required advance payment is received.
- Once the required payment is received, the standard production and delivery process can continue.

## 3. Workstation and Operator Downtime Control

The standard Downtime Entry DocType records workstation and operator downtime. This customization prevents manufacturing operations from starting when the workstation or employee is unavailable during the specified downtime period.

- **Downtime Entry** – Used the existing Workstation, Operator, From Time and To Time fields to identify active downtime.
- **Job Card** – Added validation to prevent starting a job when the workstation is under maintenance.
- **Job Card** – Prevented employees from starting an operation during their downtime period.
- **Job Card** – Displayed appropriate error messages when the workstation or employee is unavailable.
- **Job Card** – Allowed operations to start automatically once the downtime period ends.
- Implemented server-side validation using document event hooks.

## 4. Warranty Management (In Progress)

This customization is designed to manage customer warranty claims, approvals, repairs and replacements through a structured workflow. The initial DocTypes and document connections have been created.

- **Warranty Claim** – Added custom fields to the standard ERPNext DocType for warranty processing.
- **Warranty Claim** – Created a Workflow with Draft, Pending, Approved and Rejected states and their respective transitions.
- **Warranty Service Order** – Created a custom DocType to determine whether the defective watch requires repair or replacement and record the required spare parts.
- **Warranty Rework** – Created a custom DocType to manage repair and rework operations.
- **Warranty Claim, Warranty Service Order and Warranty Rework** – Connected the DocTypes using custom buttons and JavaScript.
