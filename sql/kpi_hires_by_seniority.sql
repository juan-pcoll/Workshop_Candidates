SELECT 
    s.seniority,
    COUNT(*) AS total_hires
FROM fact_applications f
JOIN dim_seniority s ON f.seniority_key = s.seniority_key
WHERE f.is_hired = 1
GROUP BY s.seniority
ORDER BY total_hires DESC;