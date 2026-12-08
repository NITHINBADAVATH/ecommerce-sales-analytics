SELECT category, COUNT(*) AS total_orders, ROUND(SUM(revenue),2) AS revenue_inr,
       ROUND(100.0 * SUM(CASE WHEN status='Returned' THEN 1 ELSE 0 END)/COUNT(*),2) AS return_rate_pct,
       DENSE_RANK() OVER (ORDER BY SUM(revenue) DESC) AS revenue_rank
FROM orders GROUP BY category ORDER BY revenue_rank;
