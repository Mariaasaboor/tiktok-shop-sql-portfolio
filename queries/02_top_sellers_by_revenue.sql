-- Query 02: Top 5 Sellers by Revenue
-- Business question: Which sellers generate the most GMV? Useful for seller tiering.
-- Skills shown: JOIN, GROUP BY, ORDER BY, LIMIT, ROUND

SELECT
    s.seller_id,
    s.seller_name,
    c.category_name,
    COUNT(o.order_id)             AS total_orders,
    ROUND(SUM(o.total_amount), 2) AS total_revenue,
    ROUND(AVG(o.total_amount), 2) AS avg_order_value
FROM orders o
JOIN sellers  s ON o.seller_id = s.seller_id
JOIN categories c ON s.category_id = c.category_id
WHERE o.status = 'completed'
GROUP BY s.seller_id, s.seller_name, c.category_name
ORDER BY total_revenue DESC
LIMIT 5;
