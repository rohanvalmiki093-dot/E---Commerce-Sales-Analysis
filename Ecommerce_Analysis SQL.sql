CREATE DATABASE data_cleaning;



USE data_cleaning;

USE olist_ecommerce_analytics;

SHOW TABLES;

SELECT *
FROM olist_orders_dataset
LIMIT 10;

USE olist_ecommerce_analytics;

SELECT 'customers' AS table_name, COUNT(*) AS total_records
FROM olist_customers_dataset

UNION ALL

SELECT 'orders', COUNT(*)
FROM olist_orders_dataset

UNION ALL

SELECT 'payments', COUNT(*)
FROM olist_order_payments_dataset

UNION ALL

SELECT 'reviews', COUNT(*)
FROM olist_order_reviews_dataset

UNION ALL

SELECT 'products', COUNT(*)
FROM olist_products_dataset

UNION ALL

SELECT 'sellers', COUNT(*)
FROM olist_sellers_dataset;

SELECT COUNT(*) AS total_orders
FROM olist_orders_dataset;


SELECT 
    order_status,
    COUNT(*) AS total_orders
FROM olist_orders_dataset
GROUP BY order_status
ORDER BY total_orders DESC;


SELECT 
    customer_city,
    COUNT(*) AS total_customers
FROM olist_customers_dataset
GROUP BY customer_city
ORDER BY total_customers DESC
LIMIT 10;

SELECT 
    ROUND(SUM(payment_value), 2) AS total_payment
FROM olist_order_payments_dataset;


SELECT
    o.order_id,
    o.customer_id,
    c.customer_city,
    o.order_status
FROM olist_orders_dataset o
INNER JOIN olist_customers_dataset c
ON o.customer_id = c.customer_id
LIMIT 20;


SELECT
    o.order_id,
    o.order_status,
    p.payment_type,
    p.payment_value
FROM olist_orders_dataset o
INNER JOIN olist_order_payments_dataset p
ON o.order_id = p.order_id
LIMIT 20;

SELECT
    payment_type,
    COUNT(*) AS total_transactions,
    ROUND(SUM(payment_value), 2) AS total_sales
FROM olist_order_payments_dataset
GROUP BY payment_type
ORDER BY total_sales DESC;

SELECT order_status, COUNT(*) AS total_orders
FROM olist_orders_dataset
GROUP BY order_status
ORDER BY total_orders DESC;

SELECT
    DATE_FORMAT(o.order_purchase_timestamp, '%Y-%m') AS month,
    ROUND(SUM(p.payment_value), 2) AS revenue
FROM olist_orders_dataset o
JOIN olist_order_payments_dataset p
ON o.order_id = p.order_id
GROUP BY month
ORDER BY month;


SELECT
    t.product_category_name_english AS category,
    COUNT(oi.order_id) AS total_orders
FROM olist_order_items_dataset oi
JOIN olist_products_dataset p
ON oi.product_id = p.product_id
JOIN product_category_name_translation t
ON p.product_category_name = t.product_category_name
GROUP BY category
ORDER BY total_orders DESC
LIMIT 10;

USE olist_ecommerce_analytics;

SHOW TABLES;

SELECT
    t.product_category_name_english AS category,
    COUNT(DISTINCT oi.order_id) AS total_orders
FROM olist_order_items_dataset oi
JOIN olist_products_dataset p
    ON oi.product_id = p.product_id
JOIN product_category_name_translation t
    ON p.product_category_name = t.product_category_name
GROUP BY category
ORDER BY total_orders DESC
LIMIT 10;

USE olist_ecommerce_analytics;

DESCRIBE product_category_name_translation;

DESCRIBE olist_products_dataset;


USE olist_ecommerce_analytics;

SELECT
    COALESCE(p.product_category_name, 'Unknown') AS category,
    COUNT(DISTINCT oi.order_id) AS total_orders
FROM olist_order_items_dataset oi
JOIN olist_products_dataset p
    ON oi.product_id = p.product_id
GROUP BY p.product_category_name
ORDER BY total_orders DESC
LIMIT 10;