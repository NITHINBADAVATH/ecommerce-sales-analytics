WITH delivered AS (
    SELECT customer_id, COUNT(*) AS orders, SUM(revenue) AS spend
    FROM orders WHERE status='Delivered' GROUP BY customer_id
)
SELECT CASE WHEN orders=1 THEN 'One-time' ELSE 'Repeat' END AS segment,
       COUNT(*) AS customers, ROUND(SUM(spend),2) AS revenue_inr
FROM delivered GROUP BY 1 ORDER BY customers DESC;
