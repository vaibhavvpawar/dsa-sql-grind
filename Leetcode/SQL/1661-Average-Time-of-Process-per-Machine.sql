-- LeetCode 1661: Average Time of Process per Machine
-- https://leetcode.com/problems/average-time-of-process-per-machine/
-- Difficulty: Easy
-- Category: Basic Joins (SQL 50)

/*
Problem:
Table: Activity
+----------------+---------+
| Column Name    | Type    |
+----------------+---------+
| machine_id     | int     |
| process_id     | int     |
| activity_type  | enum    |
| timestamp      | float   |
+----------------+---------+
(machine_id, process_id, activity_type) is the primary key.
activity_type is an ENUM ('start', 'end').

Each machine runs each process exactly once.
Write a solution to find the average time each machine takes to complete a process.
The time is the difference between 'end' and 'start' timestamps.

Return the result table with machine_id and processing_time (rounded to 3 decimal places).

Example:
Activity table:
+------------+------------+---------------+-----------+
| machine_id | process_id | activity_type | timestamp |
+------------+------------+---------------+-----------+
| 0          | 0          | start         | 0.712     |
| 0          | 0          | end           | 1.520     |
| 0          | 1          | start         | 3.140     |
| 0          | 1          | end           | 4.120     |
| 1          | 0          | start         | 0.550     |
| 1          | 0          | end           | 1.550     |
| 1          | 1          | start         | 0.430     |
| 1          | 1          | end           | 1.420     |
| 2          | 0          | start         | 4.100     |
| 2          | 0          | end           | 4.512     |
| 2          | 1          | start         | 2.500     |
| 2          | 1          | end           | 5.000     |
+------------+------------+---------------+-----------+

Output:
+------------+------------------+
| machine_id | processing_time  |
+------------+------------------+
| 0          | 0.894            |
| 1          | 0.995            |
| 2          | 1.456            |
+------------+------------------+
*/

-- TODO: Write your SQL query below
SELECT
    a1.machine_id,
    ROUND(AVG(a2.timestamp - a1.timestamp), 3) AS processing_time
FROM Activity a1
JOIN Activity a2 ON a1.machine_id = a2.machine_id
    AND a1.process_id = a2.process_id
    AND a1.activity_type = 'start'
    AND a2.activity_type = 'end'
GROUP BY a1.machine_id;