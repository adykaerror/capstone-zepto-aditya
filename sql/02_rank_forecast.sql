
WITH sku_4w AS (
    SELECT f.sku_id,m.sku_name,m.category,
        SUM(f.forecast_units) AS total_units_4w,
        SUM(f.value_inr) AS total_value_inr
    FROM forecast_next4w f
    JOIN sku_master m ON f.sku_id= m.sku_id
    GROUP BY f.sku_id, m.sku_name, m.category
),
ranked AS (
    SELECT category,sku_id,sku_name,
        ROUND(total_units_4w, 2) AS total_units_4w,
        ROUND(total_value_inr, 2) AS total_value_inr,
        SUM(total_value_inr) OVER (PARTITION BY category) AS category_value_inr,
        RANK() OVER (PARTITION BY category ORDER BY total_value_inr DESC) AS cat_rank
    FROM sku_4w
)
SELECT category,cat_rank,sku_id,sku_name,total_units_4w,total_value_inr,
    ROUND(100.0 * total_value_inr / category_value_inr, 2) AS share_pct
FROM ranked
WHERE cat_rank <= 3
ORDER BY category, cat_rank;
