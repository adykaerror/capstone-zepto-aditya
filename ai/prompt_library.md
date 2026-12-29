#          Capstone – 1 (ZEPTO)

**Part  A – clean**

**USED AI (GEMINI extension on Crome)**

Note – it can read my screen directly hence prompts were accordingly 

Prompt – 

R1--

**Task:** Write two Python functions for forecast.py using pandas and numpy:

1. baseline(weekly\_df, sku\_id, week\_no) — implements Rule R2 to compute a SKU's non-festive baseline weekly demand at target week W.

2. festive\_multipliers(origin, weekly\_df, sku\_master\_df) \-\> pd.DataFrame — implements Rules R3 and R4 to compute historical category–festival uplift multipliers using only data up to origin.

**Context:** I am building a festive-demand forecasting pipeline for a retail store. The functions receive the following DataFrames (loaded from CSVs in data/):

* weekly\_df (data/weekly\_demand.csv):

  * sku\_id (str): unique SKU identifier

  * week\_no (int): sequential Monday-start week index

  * is\_festive\_week (int): 1 if festive week, 0 otherwise

  * festival\_label (str / nullable): name of the festival (empty/null for non-festive weeks)

  * weekly\_units (float / nullable): weekly demand units

* sku\_master\_df (data/sku\_master.csv):

  * sku\_id (str): unique SKU identifier

  * category (str): product category

**Exact Rules:**

* **R2 (baseline):** For a given sku\_id and target week W (week\_no), take the mean of weekly\_units over strictly prior non-festive weeks (is\_festive\_week \== 0\) inside the inclusive 12-week lookback window \[W \- 12, W \- 1\], excluding null weekly\_units. If fewer than 4 qualifying weeks exist, return np.nan. Otherwise return the mean as a Python float.

* **R3 (Festive uplift ratio):** Filter weekly\_df to rows with week\_no \<= origin (no future leakage). Select festive rows where is\_festive\_week \== 1 and festival\_label is non-null/non-blank. For each festive row, compute baseline\_units \= baseline(hist, sku\_id, week\_no). Keep only rows where baseline\_units is non-null and \> 0, then calculate ratio \= weekly\_units / baseline\_units.

* **R4 (Category–festival multiplier):** Left-join sku\_master\_df\[\["sku\_id", "category"\]\] onto the qualifying R3 rows on sku\_id. Group by \["category", "festival\_label"\] and compute the arithmetic mean of ratio, renamed to multiplier.

**Constraints:**

* Use only the columns listed above (sku\_id, week\_no, is\_festive\_week, festival\_label, weekly\_units, and category).

* Do not use any row with week\_no \> origin anywhere inside festive\_multipliers (including when computing baseline for R3).

* Do not mutate input DataFrames in place; work on copies where needed.

* If there are no festive rows or no qualifying rows with a valid positive baseline, return an empty DataFrame with the exact columns \['category', 'festival\_label', 'multiplier'\].

* List any assumptions you make explicitly instead of guessing.

**Format:**

* Output only the two Python functions (baseline and festive\_multipliers) with concise docstrings documenting their parameters, rule logic, and return values.

* festive\_multipliers must return a pd.DataFrame with exact columns: \['category', 'festival\_label', 'multiplier'\].

* No extra helper functions, print statements, test code, or file I/O.

* Follow the code block with a brief bulleted list of **Assumptions** (if any)

D3 – 

**Festivity Uplift Audit and Corrected Query**

**Use When \--** Auditing a draft SQL uplift query against raw sales data, checking for Part A/B data-quality defects, and generating a corrected query on weekly\_demand with a before-and-after category comparison

**Inputs \--** {draft\_sql},{raw\_table},{cleaned\_table}, {sku\_master\_table},{calendar\_table}, {baseline\_weeks\_range}, {target\_week}, {origin\_cutoff}

**Prompt –**

Audit {draft\_sql} against {raw\_table}, {sku\_master\_table}, and {calendar\_table} to identify and fix data-quality and leakage defects. Use only the columns present in those tables, state every assumption and prevent guessing, and provide proof (query or exact counts) and fixes for each defect. Then rewrite the query to run on {cleaned\_table} for baseline weeks {baseline\_weeks\_range} and target week {target\_week} with cutoff week\_no \<= {origin\_cutoff}, output a before and after uplift table by category, and explain in 1–2 sentences why the corrected values differ

**Checks to be done –**

Verify duplicate rows are deduplicated before SUM() / joins (e.g., 30,374 raw rows vs. 30,324 cleaned rows in raw\_daily\_sales.csv)

sku\_id keys are normalized by TRIM(UPPER(sku\_id)) on both sides of joins to catch lowercase and trailing-space variants

extreme outliers in units\_sold (\> 1000, such as the 2000–9000 entry errors) are nulled in a numeric column without leaving strings in float columns

Festive weeks were excluded in baseline (is\_festive\_week \= 0), in units\_sold check for valued which were not null and not included, and enforce week\_no \<= {origin\_cutoff} to prevent leakage

only listed columns are referenced, assumptions are explicit, and the output includes the before-and-after category table plus the 1–2 sentence explanation

