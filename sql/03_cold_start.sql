SELECT m.sku_id,m.sku_name,m.category,m.launch_date,
    CASE WHEN w.non_festive_weeks IS NULL THEN 0 ELSE w.non_festive_weeks END AS non_festive_weeks
FROM sku_master m
LEFT JOIN (
    SELECT sku_id,COUNT(*) AS non_festive_weeks
    FROM weekly_demand
    WHERE week_no BETWEEN 133 AND 144
      AND is_festive_week = 0
      AND weekly_units IS NOT NULL
    GROUP BY sku_id
) w
ON m.sku_id = w.sku_id
WHERE (CASE WHEN w.non_festive_weeks IS NULL THEN 0 ELSE w.non_festive_weeks END) < 4
ORDER BY m.sku_id;
