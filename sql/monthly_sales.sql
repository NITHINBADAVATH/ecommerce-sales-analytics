WITH monthly AS (
    SELECT SUBSTR(order_date,1,7) AS month, ROUND(SUM(revenue),2) AS revenue_inr,
           COUNT(*) AS orders
    FROM orders GROUP BY SUBSTR(order_date,1,7)
), previous AS (
    SELECT *, LAG(revenue_inr) OVER (ORDER BY month) AS previous_revenue FROM monthly
)
SELECT month, revenue_inr, orders,
       ROUND(100.0 * (revenue_inr-previous_revenue)/NULLIF(previous_revenue,0),2) AS mom_growth_pct
FROM previous ORDER BY month;
