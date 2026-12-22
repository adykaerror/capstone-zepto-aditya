SELECT s.sku_id,c.week_no,c.week_start,c.is_festive_week,c.festival_label,
    ROUND(7.0 * AVG(s.units_sold), 2) AS weekly_units,
    MAX(s.price_inr) AS price_inr
FROM clean_daily_sales s
JOIN calendar c
  ON s.sale_date = c.date
GROUP BY s.sku_id, c.week_no, c.week_start, c.is_festive_week, c.festival_label
ORDER BY s.sku_id, c.week_no;
