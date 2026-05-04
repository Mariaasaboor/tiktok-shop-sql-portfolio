-- Query 01: Monthly GMV Trend
-- Business question: How is total revenue changing month by month across 2023?
-- Skills shown: date functions, aggregation, ORDER BY, formatting numbers

SELECT
    strftime('%Y-%m', order_date)      AS month,
    COUNT(order_id)                    AS total_orders,
    ROUND(SUM(total_amount), 2)        AS total_gmv,
    ROUND(AVG(total_amount), 2)        AS avg_order_value
FROM orders
WHERE status = 'completed'
GROUP BY strftime('%Y-%m', order_date)
ORDER BY month;
