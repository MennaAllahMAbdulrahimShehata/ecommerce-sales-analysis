-- 1. Which categories bring the most revenue?
SELECT p.category, ROUND(SUM(i.price)) AS revenue, COUNT(*) AS items
FROM delivered d JOIN order_items i USING (order_id) JOIN products p USING (product_id)
GROUP BY p.category ORDER BY revenue DESC LIMIT 10;

-- 2. Which states buy the most?
SELECT d.state, COUNT(DISTINCT d.order_id) AS orders, ROUND(SUM(i.price)) AS revenue
FROM delivered d JOIN order_items i USING (order_id)
GROUP BY d.state ORDER BY revenue DESC LIMIT 10;

-- 3. Does late delivery hurt the review score?
SELECT late, COUNT(*) AS orders, ROUND(AVG(score), 2) AS avg_score
FROM delivered WHERE late IS NOT NULL GROUP BY late;

-- 4. How many customers come back?
SELECT COUNT(*) AS customers, SUM(n > 1) AS repeat_customers,
       ROUND(100.0 * SUM(n > 1) / COUNT(*), 1) AS repeat_pct
FROM (SELECT customer_unique_id, COUNT(*) AS n FROM delivered GROUP BY customer_unique_id);

-- 5. How do people pay?
SELECT payment_type, ROUND(100.0 * SUM(payment_value) / SUM(SUM(payment_value)) OVER (), 1) AS pct
FROM payments JOIN delivered USING (order_id) GROUP BY payment_type ORDER BY pct DESC;

-- 6. Monthly revenue
SELECT d.month, ROUND(SUM(i.price)) AS revenue, COUNT(DISTINCT d.order_id) AS orders
FROM delivered d JOIN order_items i USING (order_id) GROUP BY d.month ORDER BY d.month;
