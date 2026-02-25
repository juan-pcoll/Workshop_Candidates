/* 1. Hires by Technology */
SELECT 
    t.technology,
    COUNT(*) AS total_hires
FROM fact_applications f
JOIN dim_technology t ON f.technology_key = t.technology_key
WHERE f.is_hired = 1
GROUP BY t.technology
ORDER BY total_hires DESC;


/* 2. Hires by Year */
SELECT 
    d.year,
    COUNT(*) AS total_hires
FROM fact_applications f
JOIN dim_date d ON f.date_key = d.date_key
WHERE f.is_hired = 1
GROUP BY d.year
ORDER BY d.year;


/* 3. Hires by Seniority */
SELECT 
    s.seniority,
    COUNT(*) AS total_hires
FROM fact_applications f
JOIN dim_seniority s ON f.seniority_key = s.seniority_key
WHERE f.is_hired = 1
GROUP BY s.seniority
ORDER BY total_hires DESC;


/* 4. Hires by Country over Years */
SELECT 
    c.country,
    d.year,
    COUNT(*) AS total_hires
FROM fact_applications f
JOIN dim_country c ON f.country_key = c.country_key
JOIN dim_date d ON f.date_key = d.date_key
WHERE f.is_hired = 1
AND c.country IN ('USA', 'Brazil', 'Colombia', 'Ecuador')
GROUP BY c.country, d.year
ORDER BY d.year, c.country;


/* 5. Hire Rate (%) */
SELECT 
    ROUND(
        100.0 * SUM(CASE WHEN is_hired = 1 THEN 1 ELSE 0 END) / COUNT(*),
        2
    ) AS hire_rate_percentage
FROM fact_applications;


/* 6. Technology Success Rate */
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