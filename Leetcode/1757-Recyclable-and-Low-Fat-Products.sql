-- LeetCode 1757: Recyclable and Low Fat Products
-- https://leetcode.com/problems/recyclable-and-low-fat-products/
-- Difficulty: Easy
-- Category: Basic Select / WHERE clause

/*
Problem:
Table: Products
+-------------+---------+
| Column Name | Type    |
+-------------+---------+
| product_id  | int     |
| low_fats    | enum    |
| recyclable  | enum    |
+-------------+---------+
product_id is the primary key.
low_fats is an ENUM ('Y', 'N').
recyclable is an ENUM ('Y', 'N').

Find the product_id of products that are both low fat (low_fats = 'Y') and recyclable (recyclable = 'Y').

Example:
Products table:
+-------------+----------+------------+
| product_id  | low_fats | recyclable |
+-------------+----------+------------+
| 0           | Y        | N          |
| 1           | Y        | Y          |
| 2           | N        | Y          |
| 3           | Y        | Y          |
| 4           | N        | N          |
+-------------+----------+------------+

Output:
+-------------+
| product_id  |
+-------------+
| 1           |
| 3           |
+-------------+
*/

-- TODO: Write your SQL query below
SELECT product_id
FROM Products
WHERE low_fats = 'Y' AND recyclable = 'Y';