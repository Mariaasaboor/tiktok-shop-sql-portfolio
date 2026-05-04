-- Query 08: Seller Performance Ranking within Category
-- Business question: Who are the top sellers in each category?
-- Useful for category-level leaderboards and seller incentive programmes.
-- Skills shown: RANK window function, PARTITION BY, CTE

WITH seller_stats AS (
    SELECT
        s.seller_id,
        s.seller_name,
        c.category_name,
        COUNT(o.order_id)             AS total_orders,
        ROUND(SUM(o.total_amount), 2) AS total_revenue
    FROM orders o
    JOIN sellers    s ON o.seller_id   = s.seller_id
    JOIN categories c ON s.category_id = c.category_id
    WHERE o.status = 'completed'
    GROUP BY s.seller_id, s.seller_name, c.category_name
)
SELECT
    category_name,
    seller_name,
    total_orders,
    total_revenue,
    RANK() OVER (
        PARTITION BY category_name
        ORDER BY total_revenue DESC
    ) AS rank_in_category
FROM seller_stats
ORDER BY category_name, rank_in_category;
