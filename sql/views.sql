-- One row per delivered order, January 2017 to August 2018 (the complete months).
DROP VIEW IF EXISTS delivered;
CREATE VIEW delivered AS
SELECT o.order_id, c.customer_unique_id, c.state,
       substr(o.purchased_at, 1, 7) AS month,
       CASE WHEN o.delivered_at IS NULL THEN NULL
            ELSE date(o.delivered_at) > date(o.estimated_at) END AS late,
       (SELECT AVG(score) FROM reviews r WHERE r.order_id = o.order_id) AS score
FROM orders o JOIN customers c USING (customer_id)
WHERE o.status = 'delivered' AND substr(o.purchased_at, 1, 7) BETWEEN '2017-01' AND '2018-08';
