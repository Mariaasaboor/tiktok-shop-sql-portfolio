-- Query 10: Seller Cohort Analysis — New vs Established Sellers
-- Business question: Do sellers who joined more recently perform differently?
-- Groups sellers by join year and compares average revenue per seller.
-- Skills shown: strftime on joined_date, GROUP BY cohort, AVG, CTE

WITH seller_revenue AS (
    SELECT
        s.seller_id,
        s.seller_name,
        strftime('%Y', s.joined_date)  AS join_year,
        ROUND(SUM(o.total_amount), 2)  AS total_revenue,
        COUNT(o.order_id)              AS total_orders
    FROM sellers s
    LEFT JOIN orders o
        ON s.seller_id = o.seller_id
        AND o.status = 'completed'
    GROUP BY s.seller_id, s.seller_name, strftime('%Y', s.joined_date)
)
SELECT
    join_year                               AS seller_cohort,
    COUNT(seller_id)                        AS number_of_sellers,
    ROUND(AVG(total_revenue), 2)            AS avg_revenue_per_seller,
    ROUND(AVG(total_orders), 1)             AS avg_orders_per_seller,
    ROUND(SUM(total_revenue), 2)            AS cohort_total_revenue
FROM seller_revenue
GROUP BY join_year
ORDER BY join_year;
