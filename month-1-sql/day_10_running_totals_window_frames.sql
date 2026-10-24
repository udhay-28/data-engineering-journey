-- Day 10: Cumulative Running Totals using Window Frames
-- Demonstrates explicit frame boundaries (ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW)
-- and running customer spend tracking.

-- 1. Schema Setup
CREATE TABLE customer_orders (
    order_id INT,
    customer_id INT,
    order_date DATE,
    order_amount INT
);

INSERT INTO customer_orders (order_id, customer_id, order_date, order_amount) VALUES
(101, 1, '2026-10-01', 500),
(102, 1, '2026-10-03', 300),
(103, 1, '2026-10-07', 1200),
(104, 2, '2026-10-02', 1500),
(105, 2, '2026-10-05', 700);

-- 2. Cumulative Pipeline Query
SELECT 
    order_id,
    customer_id,
    order_date,
    order_amount,
    -- Running cumulative sum partitioned per customer
    SUM(order_amount) OVER (
        PARTITION BY customer_id 
        ORDER BY order_date ASC 
        ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW
    ) AS running_total_spend,
    -- Running average order value to track customer spend trends
    ROUND(
        AVG(order_amount) OVER (
            PARTITION BY customer_id 
            ORDER BY order_date ASC 
            ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW
        ), 2
    ) AS running_avg_spend
FROM customer_orders
ORDER BY customer_id ASC, order_date ASC;