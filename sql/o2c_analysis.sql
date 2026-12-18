-- Adapt DATEDIFF syntax to your SQL dialect.
-- Order-to-invoice elapsed days
SELECT order_id, segment, order_value,
       DATEDIFF(day, order_date, invoice_date) AS order_to_invoice_days
FROM o2c_transactions
WHERE invoice_date IS NOT NULL;

-- Paid late vs paid on time
SELECT CASE WHEN payment_date > due_date THEN 'Paid late' ELSE 'Paid on time' END AS payment_status,
       COUNT(*) AS invoice_count, SUM(order_value) AS paid_value
FROM o2c_transactions
WHERE payment_date IS NOT NULL
GROUP BY CASE WHEN payment_date > due_date THEN 'Paid late' ELSE 'Paid on time' END;

-- Unpaid order value proxy by segment (not ledger receivables)
SELECT segment, COUNT(*) AS unpaid_orders, SUM(order_value) AS open_order_value_proxy
FROM o2c_transactions
WHERE payment_date IS NULL
GROUP BY segment
ORDER BY open_order_value_proxy DESC;

-- Dispute volume by channel
SELECT channel, COUNT(*) AS orders,
       SUM(CASE WHEN disputed = 'Yes' THEN 1 ELSE 0 END) AS disputed_orders
FROM o2c_transactions GROUP BY channel;
