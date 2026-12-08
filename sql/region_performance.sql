SELECT region, COUNT(*) AS total_orders, ROUND(SUM(revenue),2) AS revenue_inr,
       ROUND(100.0*SUM(CASE WHEN status='Delivered' THEN 1 ELSE 0 END)/COUNT(*),2) AS delivery_rate_pct
FROM orders GROUP BY region ORDER BY revenue_inr DESC;
