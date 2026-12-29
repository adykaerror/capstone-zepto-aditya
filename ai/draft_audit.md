Query 1 \-- Duplicate rows leading to double-counted sums

* Proof \--  30,374 raw rows vs. 30,324 rows after deduplicating 50 exact duplicates in cell 2 (SUM(d.units\_sold) inflates weekly totals)

  * Fix \-- Deduplicate raw\_daily\_sales before aggregating, or read from clean\_daily\_sales / weekly\_demand

Query 2 – sku\_id is unnormalized and white space causing join to break

* Proof \-- Cell 1 injects lowercase (p \< 0.04) and trailing-space (p \< 0.07) sku\_id values; INNER JOIN sku\_master s ON d.sku\_id \= s.sku\_id drops mismatched rows

  * Fix \-- Normalize with TRIM(UPPER(sku\_id)) on both sides before joining

Query 3 \-- Extreme units\_sold entry errors distorting sums and averages

* Proof \-- Cell 1 injects 12 outliers in 2000..9000 (units\_sold \> 1000\)

  * Fix \-- Quarantine or null out-of-range units\_sold values in a numeric column (and avoid '' in float64, which caused the FutureWarning in cell 2\)

Query 4 \-- Unfiltered festive weeks in baseline and no origin cutoff

* Proof \-- base computes AVG(units) over week\_no BETWEEN 83 AND 94 without excluding festive weeks or enforcing week\_no \<= origin

  * Fix \-- Filter baseline weeks to is\_festive\_week \= 0 and enforce week\_no \<= origin

Corrected query on weekly\_demand:

WITH base AS (

SELECT m.category, AVG(w.weekly\_units) AS base\_units

FROM weekly\_demand w JOIN sku\_master m ON TRIM(UPPER(w.sku\_id)) \= TRIM(UPPER(m.sku\_id))

WHERE w.week\_no BETWEEN 83 AND 94

AND w.is\_festive\_week \= 0

AND w.weekly\_units IS NOT NULL

GROUP BY m.category),

diwali\_wk AS (

SELECT m.category, SUM(w.weekly\_units) AS diwali\_week\_units

FROM weekly\_demand w

JOIN sku\_master m ON TRIM(UPPER(w.sku\_id)) \=TRIM(UPPER(m.sku\_id))

WHERE w.week\_no \=95

AND w.weekly\_units IS NOT NULL

GROUP BY m.category

)

SELECT d.category, ROUND(d.diwali\_week\_units, 2\) AS diwali\_week\_units, ROUND(b.base\_units, 0\) AS base\_units,

ROUND(d.diwali\_week\_units / b.base\_units, 2\) AS uplift

FROM diwali\_wk d

JOIN base b ON d.category \= b.category

ORDER BY d.category;

