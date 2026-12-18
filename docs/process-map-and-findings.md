# Process Map, KPI Definitions & Recommendations

## Process map
**Order:** receive order → validate customer, item, quantity and terms → accept order.  
**Fulfilment:** pick / pack / dispatch → confirm delivery or service completion.  
**Billing:** prepare invoice → validate tax and references → issue invoice.  
**Collection:** monitor due date → receive payment → apply cash → close item.

## KPI definitions
| KPI | Definition |
|---|---|
| Order-to-invoice days | Invoice date minus order date |
| Invoice-to-payment days | Payment date minus invoice date for paid rows |
| Order-to-cash days | Payment date minus order date for paid rows |
| Paid-late rate | Paid rows after due date / all paid rows |
| Dispute rate | Disputed orders / all orders |
| Open order value proxy | Sum of order value where payment date is blank |

## Control points
Validate order details before acceptance; require fulfilment evidence before invoicing; validate invoice references; assign dispute owner and reason; match receipts to invoices and investigate unapplied cash.

## Recommendations to validate
1. Standardise order and invoice data requirements.
2. Capture timestamps at each hand-off to locate queue time.
3. Route disputes and holds to accountable owners.
4. Monitor unpaid items by ageing and segment.
5. Reconcile report totals to ERP subledger and general ledger.

## Discovery questions
How are partial shipments, credit notes, deductions and disputed invoices treated? Which ERP date defines invoice issue? What is the authoritative source for payment and cash application?
