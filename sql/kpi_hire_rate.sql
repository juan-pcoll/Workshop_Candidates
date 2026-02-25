SELECT 
    ROUND(
        100.0 * SUM(CASE WHEN is_hired = 1 THEN 1 ELSE 0 END) / COUNT(*),
        2
    ) AS hire_rate_percentage
FROM fact_applications;