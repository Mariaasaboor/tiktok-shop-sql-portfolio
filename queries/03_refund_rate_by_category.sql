-- Query 03: Refund Rate by Category
-- Business question: Which product categories have the highest refund rates?
-- High refund rates signal quality issues or misleading listings.
-- Skills shown: CASE WHEN, subquery, percentage calculation, JOIN

SELECT
    c.category_name,
    COUNT(o.order_id)                                              AS total_orders,
    SUM(CASE WHEN o.status = 'refunded' THEN 1 ELSE 0 END)        AS refunded_orders,
    ROUND(
        100.0 * SUM(CASE WHEN o.status = 'refunded' THEN 1 ELSE 0 END)
        / COUNT(o.order_id), 2
    )                                                              AS refund_rate_pct
FROM orders o
JOIN sellers    s ON o.seller_id    = s.seller_id
JOIN categories c ON s.category_id  = c.category_id
GROUP BY c.category_name
ORDER BY refund_rate_pct DESC;
