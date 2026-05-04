-- Query 07: Month-over-Month GMV Growth
-- Business question: Is revenue growing? By how much compared to last month?
-- Skills shown: CTE, LAG window function, percentage change calculation

WITH monthly AS (
    SELECT
        strftime('%Y-%m', order_date)  AS month,
        ROUND(SUM(total_amount), 2)    AS gmv
    FROM orders
    WHERE status = 'completed'
    GROUP BY strftime('%Y-%m', order_date)
)
SELECT
    month,
    gmv,
    LAG(gmv) OVER (ORDER BY month)   AS prev_month_gmv,
    ROUND(
        100.0 * (gmv - LAG(gmv) OVER (ORDER BY month))
        / LAG(gmv) OVER (ORDER BY month), 2
    )                                 AS mom_growth_pct
FROM monthly
ORDER BY month;
