-- Query 06: Revenue Share by Category
-- Business question: What percentage of total GMV does each category contribute?
-- Skills shown: window functions (SUM OVER), percentage of total, CTE

WITH category_revenue AS (
    SELECT
        c.category_name,
        ROUND(SUM(o.total_amount), 2) AS category_gmv
    FROM orders o
    JOIN sellers    s ON o.seller_id   = s.seller_id
    JOIN categories c ON s.category_id = c.category_id
    WHERE o.status = 'completed'
    GROUP BY c.category_name
)
SELECT
    category_name,
    category_gmv,
    ROUND(
        100.0 * category_gmv / SUM(category_gmv) OVER (), 2
    ) AS gmv_share_pct
FROM category_revenue
ORDER BY category_gmv DESC;
