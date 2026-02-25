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