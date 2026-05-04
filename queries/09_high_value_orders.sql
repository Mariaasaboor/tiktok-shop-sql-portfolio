-- Query 09: High-Value Orders (Above Average)
-- Business question: Which completed orders are worth more than the average order value?
-- Skills shown: subquery in WHERE clause, filtering with aggregates

SELECT
    o.order_id,
    o.order_date,
    s.seller_name,
    o.total_amount,
    ROUND((SELECT AVG(total_amount) FROM orders WHERE status = 'completed'), 2) AS avg_order_value
FROM orders o
JOIN sellers s ON o.seller_id = s.seller_id
WHERE
    o.status = 'completed'
    AND o.total_amount > (
        SELECT AVG(total_amount)
        FROM orders
        WHERE status = 'completed'
    )
ORDER BY o.total_amount DESC
LIMIT 20;
