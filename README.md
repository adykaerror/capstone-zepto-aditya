# README

A1 \--

| Rule \-1  | drop exact duplicate rows; |
| :---- | :---- |
| Fix code  | df \= df.drop\_duplicates() \# drop\_duplicates checks for the similar data and deletes one and we used that function on “df” hence all rows will be checked |
| Check code | print(df.duplicated().value\_counts()) \#before – we got “True” for 50 and “False” for 30324 rows total of 30,374 rows \#after – we got “True”  for non and 30324 of rows left |
| Rule \-2 | strip spaces from `sku_id` and make it uppercase; |
| Fix code | df\['sku\_id'\] \= df\['sku\_id'\].str.strip().str.upper() |
| Check code | print(df\["sku\_id"\].nunique()) \# before – we were getting 96 unique rows of sku\_id becz even the rowes which were same were considered different becz of spacing and capitalization \# after – we got 33 rows which was meaningfull as number of sku\_id was till “SKU033” |
| Rule \-3 | turn `selling_price` text (for example "₹560" or "Rs. 560") into a whole number column `price_inr` (when you replace text by a pattern with `str.replace`, pass `regex=True`); |
| Fix code | df \["price\_inr"\] \= df\["selling\_price"\].str.replace( r"\[^0-9\]","", regex=True).astype(int) |
| Check code | df\["coloumn name"\].sum() \# if we ran the code with the “selling\_price” in coloumn name it din’t work becz the column contain “rs” or rupee sign etc. \# if we ran the code with the name of “price\_inr” it gave us sum of all degits which was  14022120 showing all digits were whole number and removal of chracters |
| Rule \-4 | `units_sold` above 1,000 is an entry error: set it blank; |
| Fix code | df.loc\[df\["units\_sold"\] \> 1000, "units\_sold"\] \= '' |
| Check code | print(df\[df\["units\_sold"\] \> 1000\]) \# before \- if we ran the code it showed us the rows having unit\_sold more then 1k  \# after – if we ran the code it didn’t show anything proving all rows were blanked out |
| Rule \-5  | every other blank `units_sold` stays blank; it is not 0, because filling it would invent sales. |
| Fix code | null |
| Check code | In our rule rule 4 when we were cleaning the units sold we replaced it with “ ” instead of making them zero hence they are not “0” We can check it by  print(df.nunique()) \# before – units sold was 285 \# after – units cold was 274  |

units\_sold –

Do I need this column? 

Yes — “units\_sold” is required to calculate weekly demand (“weekly\_units”) for forecasting.

What does a blank mean? 

Either an unrecorded daily sale or an entry error above 1,000 that was intentionally blanked out during the cleaning.

Would filling it invent information? 

Yes — replacing blanks with “0” pretends zero units were sold on those days, which gives an confirmation of no sales but in reality it’s unsure.

C2 \-- 

Result 

Overall MAPE

ape\_model       0.088135

ape\_baseline    0.162227

dtype: float64 

Festive vs. Non-Festive MAPE

                    

week\_type       ape\_model    ape\_baseline                       

Festive               0.103917       0.281739

Non-Festive      0.076862       0.076862 

MAPE by Category

               

category            ape\_model    ape\_baseline                     

Beverages         0.079256        0.110537

Diyas & Decor  0.100674        0.201085

Dry Fruits          0.100973        0.185935

Snacks                0.087044        0.162736

Staples               0.081656        0.092097

Sweets               0.079206        0.220975

C3 \--

Result 

mu: 0.019203

s:  0.111495

Within mu \+ \- 1s: 66.94%(empirical rule: 68%)

Within mu \+ \- 2s: 96.94%(empirical rule: 95%)

Backtest actuals inside band: 96.67%

E2 –

Model \--

Forecasts of both units and INR for 30 key SKUs for weeks 145-148 (from 6th October to 2nd November 2025\) based on 144 weeks of historical data – from Monday 2nd January 2023 (week 1\) through to Sunday 5th October 2025 (week 144).

Approach \--

Weekly units are calculated as 7 times the average of non-zero units sold per day(units\_sold).

Baseline is defined as the average of non-festival weekly units for weeks W-12 to W-1 (minimum of 4 weeks).

Festival ratio is then festival weekly units divided by baseline.

For each (category, festival\_label) pair, a multiplier is derived as the average of ratios for relevant SKUs and weeks up to and including the origin week.

Week O+h forecasts are then produced as baseline for week O+1 multiplied by (or 1 for non-festival) the relevant multiplier. INR is then units multiplied by price\_inr.

Accuracy \--

Accuracy bounds: C2 MAPE overall 8.8%, festive 10.4%, non-festive 7.7% (model) vs 16.2% / 28.2% / 7.7% (no-uplift); C3 μ \= 0.019, s \= 0.111, band forecast × (1 \+ 0.019 ± 1.96 × 0.111), within μ ± 1s 66.94%, within μ ± 2s 96.94%, inside band 96.67%.

Drift \--

Overall: 4 week moving average ape \> 13.2%( 1.5 x average backtest MAPE of 8.8%).

Festival multipliers: post-festival ape by category \>15.6% (or 1.5 x backtest festive MAPE).

Bias: 4 week moving average relative error \> 0.223 (2 x s).

Constraints \--

Artificial data is used (not Zepto data).

Only 2 or 3 previous festivals per festival.

Static prices for SKUs (no variable pricing or out-of-stock modelling).

E3 –

( c ) 

sku\_id         category     week\_no baseline\_units  navratri\_multiplier predicted\_units actual\_units  ape\_pct    

SKU031   Sweets             143       613.0     1.2476           764.78         886.0    13.68

SKU031  Sweets              144       613.0     1.2476           764.78         718.0     6.51

SKU032   Sweets             143       505.5     1.2476           630.66         804.0    21.56

SKU032   Sweets             144       505.5     1.2476           630.66         791.0    20.27

SKU033   Diyas & Decor 143       304.5     1.1080           337.40         409.0    17.51

SKU033   Diyas & Decor   144     304.5     1.1080           337.40         370.0     8.81

Mean APE across 6 SKU-weeks: 14.72%

**note (E3(c)):** The category Navratri multipliers from festive\_multipliers(144, ...) already include weeks 143 and 144 for the 30 core SKUs, so this is not a strictly out-of-sample test—it slightly flatters the fit (in-period overlap)

( d ) 

sku\_id   n\_weeks  baseline\_units  sample\_sd  margin\_of\_error  ci\_lower  ci\_upper

SKU031        2           613.0                 59.40             82.32                  530.68    695.32

SKU032        2           505.5                 84.15             116.62                388.88    622.12

SKU033        2           304.5                  43.13            59.78                  244.72    364.28

With only $n=2$ non-festive weeks (weeks 141–142), this normal-based 95% interval ($±1.96×SD/\sqrt{n}$) should not be trusted. A sample SD from two points is highly unstable (with 1 degree of freedom, the true $t$\-multiplier is $12.71$, not $1.96$), and the two observations could be noisy launch-period demand. The resulting interval severely understates uncertainty; treat it as a rough directional check, not a reliable confidence bound.

