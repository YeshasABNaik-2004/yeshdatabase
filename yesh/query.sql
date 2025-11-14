SELECT
    o.order_id,
    o.order_date,
    c.customer_name,
    c.customer_email,
    ROUND(SUM(oi.quantity * oi.unit_price), 2) AS computed_total,
    o.recorded_total,
    p.payment_status,
    p.payment_method,
    GROUP_CONCAT(DISTINCT pr.product_name) AS product_names,
    SUM(oi.quantity) AS num_items
FROM orders AS o
JOIN customers AS c ON c.customer_id = o.customer_id
JOIN order_items AS oi ON oi.order_id = o.order_id
JOIN products AS pr ON pr.product_id = oi.product_id
JOIN payments AS p ON p.order_id = o.order_id
GROUP BY
    o.order_id,
    o.order_date,
    c.customer_name,
    c.customer_email,
    o.recorded_total,
    p.payment_status,
    p.payment_method
ORDER BY o.order_date DESC, o.order_id DESC
LIMIT 25;
