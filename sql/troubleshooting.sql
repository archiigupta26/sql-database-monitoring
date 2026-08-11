USE monitoring_db;

-- INVESTIGATION: Find duplicate emails

SELECT
    email,
    COUNT(*) AS occurrence_count
FROM customers
WHERE email IS NOT NULL
GROUP BY email
HAVING COUNT(*) > 1;