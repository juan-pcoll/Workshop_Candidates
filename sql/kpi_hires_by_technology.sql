SELECT 
        t.technology,
        COUNT(*) AS total_hires
    FROM fact_applications f
    JOIN dim_technology t ON f.technology_key = t.technology_key
    WHERE f.is_hired = 1
    GROUP BY t.technology
    ORDER BY total_hires DESC;