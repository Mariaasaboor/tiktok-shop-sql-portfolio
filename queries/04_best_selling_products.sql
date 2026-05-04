-- Query 04: Best-Selling Products by Units Sold
-- Business question: Which products move the most volume?
-- Useful for inventory planning and promotional decisions.
-- Skills shown: multi-table JOIN, SUM on order_items, GROUP BY, LIMIT

SELECT
    p.product_id,
    p.product_name,
    c.category_name,
    s.seller_name,
    SUM(oi.quantity)               AS units_sold,
    ROUND(SUM(oi.line_total), 2)   AS total_revenue,
    ROUND(p.price, 2)              AS unit_price
FROM order_items oi
JOIN orders     o  ON oi.order_id   = o.order_id
JOIN products   p  ON oi.product_id = p.product_id
JOIN categories c  ON p.category_id = c.category_id
JOIN sellers    s  ON p.seller_id   = s.seller_id
WHERE o.status = 'completed'
GROUP BY p.product_id, p.product_name, c.category_name, s.seller_name, p.price
ORDER BY units_sold DESC
LIMIT 10;
