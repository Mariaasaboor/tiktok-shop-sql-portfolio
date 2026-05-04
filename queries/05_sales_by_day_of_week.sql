-- Query 05: Sales by Day of Week
-- Business question: Which days of the week drive the most orders and revenue?
-- Informs decisions about when to schedule flash sales and ad spend.
-- Skills shown: strftime for day extraction, CASE WHEN for readable labels, ORDER BY custom sort

SELECT
    CASE strftime('%w', order_date)
        WHEN '0' THEN '1_Sunday'
        WHEN '1' THEN '2_Monday'
        WHEN '2' THEN '3_Tuesday'
        WHEN '3' THEN '4_Wednesday'
        WHEN '4' THEN '5_Thursday'
        WHEN '5' THEN '6_Friday'
        WHEN '6' THEN '7_Saturday'
    END                                AS day_of_week,
    COUNT(order_id)                    AS total_orders,
    ROUND(SUM(total_amount), 2)        AS total_gmv,
    ROUND(AVG(total_amount), 2)        AS avg_order_value
FROM orders
WHERE status = 'completed'
GROUP BY strftime('%w', order_date)
ORDER BY day_of_week;
