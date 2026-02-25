SELECT 
    t.technology,
    COUNT(*) AS total_applications,
    SUM(f.is_hired) AS total_hires,
    ROUND(
        100.0 * SUM(f.is_hired) / COUNT(*),
        2
    ) AS success_rate_percentage
FROM fact_applications f
JOIN dim_technology t ON f.technology_key = t.technology_key
GROUP BY t.technology
ORDER BY success_rate_percentage DESC;