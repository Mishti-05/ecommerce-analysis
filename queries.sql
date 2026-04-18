-- ============================================================
-- E-Commerce Customer Purchase Analysis — SQL Queries
-- ============================================================
-- Setup: Create and populate the table

CREATE TABLE purchases (
    customer_id    INT,
    customer_name  VARCHAR(50),
    city           VARCHAR(50),
    product        VARCHAR(50),
    quantity       INT,
    price          INT
);

INSERT INTO purchases VALUES
(1,'Arjun','Pune','Mobile',1,20000),
(2,'Sneha','Mumbai','Laptop',1,60000),
(3,'Akash','Pune','Headphones',2,2000),
(4,'Ritu','Nagpur','Tablet',1,25000),
(5,'Meena','Mumbai','Mobile',2,20000),
(6,'Vivek','Pune','Laptop',1,60000),
(7,'Priya','Nagpur','Headphones',3,2000),
(8,'Rohit','Mumbai','Tablet',2,25000),
(9,'Anjali','Pune','Mobile',1,20000),
(10,'Saurabh','Mumbai','Laptop',1,60000),
(11,'Deepa','Nagpur','Mobile',2,20000),
(12,'Karan','Pune','Tablet',1,25000),
(13,'Pooja','Mumbai','Headphones',4,2000),
(14,'Nitin','Nagpur','Laptop',1,60000),
(15,'Swati','Pune','Mobile',3,20000);

-- Query 1: Display all purchase records
SELECT * FROM purchases;

-- Query 2: Total spending per customer 
SELECT
    customer_name,
    SUM(quantity * price) AS total_spend
FROM purchases
GROUP BY customer_name
ORDER BY total_spend DESC;

-- Query 3: Most purchased product (by quantity) 
SELECT
    product,
    SUM(quantity) AS total_units_sold
FROM purchases
GROUP BY product
ORDER BY total_units_sold DESC
LIMIT 1;

-- Query 4: City-wise revenue 
SELECT
    city,
    SUM(quantity * price) AS city_revenue
FROM purchases
GROUP BY city
ORDER BY city_revenue DESC;
