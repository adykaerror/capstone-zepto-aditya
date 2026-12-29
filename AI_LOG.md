AI\_LOG

AI Usage –

Ai Tool – (Gemini extension on chrome)

Note – it can read my screen directly hence prompts will be accordingly at some tasks

1. Data Cleaning (data/clean\_daily\_sales.csv) 

   prompt: null

   solution: null 

   What I changed: null

2. Weekly Demand SQL (sql/01\_weekly\_demand.sql) 

   prompt: inside the google collab in have written some of my sql query in my latest cell now it’s showing error why am I getting this error and how am I supposed to put this query inside an file 

   solution: %%writefile“file directory” is a way using which I can put my code or query inside a file instead of executing the code it can also create the directory if it doesn’t exist 

   What I changed: inside my code I wrote %%writefile sql/01\_weekly\_demand.sql and same for other codes to to make a file and folder of them inside the collab itself

3. Forecasting Model (forecast.py — Rules R2, R3, R4, R5) 

   Prompt: give me a small description of the functions I have defined inside my function 

   Working of functions –

   baseline \- Computes a SKU's normal (non-festive) weekly demand by averaging weekly\_units over the past 12 weeks

   festive\_multipliers \- Calculates the average demand multiplier for each category and festival\_label pair by dividing each festive week's actual demand by its baseline(), using only data up to origin

   make\_forcast \- Generates the 4-week forecast (origin \+ 1 to origin \+ 4\) for all qualifying SKUs by multiplying each SKU's baseline (at origin \+ 1\) by the matching festive multiplier (or 1.0 for non-festive weeks), then attaches the latest price\_inr and computes value\_inr

   don’t add content by yourself or make any assumption stick to the code and it’s defined working

   solution: Gemini generated three different paras for me which are defining the code written inside forcast.py

   What I changed: added one para before each def

4. Forecast Ranking SQL (sql/02\_rank\_forecast.sql) 

   prompt: null 

   solution: null 

   What I changed: null

5. Backtesting & MAPE Evaluation (backtest.py) 

   prompt: In google collab, I am using pandas and I'm running make\_forecast() inside a loop for multiple origins (94, 113, 134\) and stacking the returned DataFrames into one table with pd.concat(). How do I add an origin column as the very first column of each DataFrame before appending it, so I can track which cutoff week each row belongs to 

   solution: fc.insert(0, "origin", origin) I came to know about insert which I might not have understood during class and added an column in my table 

   What I changed:  fc.insert (0, "origin", origin)

6. Error Bands & Empirical Rule 

   prompt:

   Task \--

   Write Python (pandas) code to quantify forecast uncertainty from my backtest results and attach a 95% prediction interval (lower and upper demand bounds) to my 4-week Diwali forecast CSV (outputs/forecast\_next4w.csv). Specifically

1. Compute the relative error e \= (weekly\_units \- forecast\_units) / forecast\_units across all backtest rows

2. Calculate the mean (mu) and standard deviation (s) of the errors, and check empirical rule coverage (within mu ± 1s ≈ 68% and mu ± 2s ≈ 95%)

3. Build 95% prediction bands on the backtest using forecast\_units \* (1 \+ mu ± 1.96 \* s) and print the percentage of actuals that fall inside the band

4. Add lower\_units and upper\_units columns using those same bounds to outputs/forecast\_next4w.csv and save the updated file.

   Context

   I am building a retail festive demand forecasting pipeline in Python (pandas, NumPy) and SQL for 33 SKUs across 6 categories (30 core SKUs launched 2023-01-02 and 3 cold-start SKUs launched 2025-09-08). The dataset covers daily sales from 2023-01-02 to 2025-10-05 with a 4-week Diwali forecast horizon (origin \= 144, weeks 145–148).

   Key Components

   Data Cleaning & Aggregation, Forecasting Rules, Backtesting & Uncertainty Bands ,Cold-Start SKUs

    

   solution: gemini gave me an code to 

                    filter out error over backtest rows 

                    checked the empirical rule 

                     added lower untis and upper units 

   What I changed: null (just checked and understood the working of code)

7. Cold-Start Identification (sql/03\_cold\_start.sql) 

   prompt: null 

   solution: null 

   What I changed: null

8. Cold-Start Forecast, Navratri Check & Confidence Intervals (outputs/forecast\_cold\_start.csv) 

   prompt: null 

   solution: null 

   What I changed: null