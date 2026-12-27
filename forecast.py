import numpy as np
import pandas as pd
weekly_df =pd.read_csv("data/weekly_demand.csv")
sku_master_df =pd.read_csv("data/sku_master.csv")
calendar_df = pd.read_csv("data/calendar.csv")

"""Rules-- R2, R3, R4, and R5"""

"""Rule R2-- Calculate the baseline weekly demand for a SKU at week W

    Baseline is the mean value of weekly_units of SKU's within the weeks not having
    festivel within the weeks of [W - 12, W - 1]
    A SKU qualifies only if it has minimum 4 of non-festive weeks;
    otherwise it's a cold started SKU and will return np.nan

    Parameters--

    weekly_df : pd.DataFrame
    Weekly demand table containing
    ['sku_id', 'week_no', 'weekly_units', 'is_festive_week']

    sku_id : str
    SKU for which the function needs to evaluate

    week_no : int
    Targeted week "W"

    Return

        non-festive weekly_units in [W - 12, W - 1], or np.nan if
        fewer than 4 qualifying weeks exist.
    """

def baseline(weekly_df, sku_id, week_no):
    window = weekly_df[
        (weekly_df["sku_id"] == sku_id)
        &(weekly_df["week_no"] >= week_no -12)&(weekly_df["week_no"]<= week_no -1)
        &(weekly_df["is_festive_week"] ==0)& (weekly_df["weekly_units"].notna())
    ]

    if len(window) < 4:
        return np.nan

    return float(window["weekly_units"].mean())

    """
  Rules

    R3 and R4-- Calculate category and festival_label from multipliers to origin

    For every festive week and SKU, calculate the ratio of weekly_units(W)/baseline(W)
    and takes the mean ratio by each category and festival_label for all
    selected SKUs and festive weeks by making sure nothing is used after origine

  Parameters

    origin--
        Cutoff week O, only rows with week_no <= origin are used

    weekly_df --
        Weekly demand table containing ['sku_id', 'week_no', 'weekly_units',
        'is_festive_week', 'festival_label']

    sku_master_df --
        SKU metadata table having ['sku_id','category']

  Returns

    pd.DataFrame--
        Columns: ['category', 'festival_label', 'multiplier']
    """
def festive_multipliers(origin,weekly_df,sku_master_df) -> pd.DataFrame:

    hist = weekly_df[weekly_df["week_no"] <= origin].copy()
    festive_rows = hist[
        (hist["is_festive_week"] == 1)& (hist["festival_label"].notna())
        & (hist["festival_label"].astype(str).str.strip() != "")
    ].copy()
    if festive_rows.empty:
        return pd.DataFrame(columns=["category", "festival_label", "multiplier"])

    # R3 --
    festive_rows["baseline_units"] = festive_rows.apply(
        lambda r: baseline(hist, r["sku_id"], int(r["week_no"])), axis=1
    )

    valid = festive_rows[
        festive_rows["baseline_units"].notna() & (festive_rows["baseline_units"] > 0)
    ].copy()

    if valid.empty:
        return pd.DataFrame(columns=["category", "festival_label", "multiplier"])

    valid["ratio"] = valid["weekly_units"] / valid["baseline_units"]


    valid = valid.merge(sku_master_df[["sku_id", "category"]], on="sku_id", how="left")

    # R4--
    mult_df = (
        valid.groupby(["category", "festival_label"],as_index=False)["ratio"]
        .mean().rename(columns={"ratio": "multiplier"})
    )

    return mult_df


    """
rule R5 --

    Generate an 4 week forecast from origin+1 to +4) for all
    selected SKUs using data till the range of origin

    each horizon week O+h(h = 1..4)
    forecast_units = baseline(O+1) * multiplier(category, festival_label)
    where multiplier defaults to 1.0 if the week dosent have festival_label
    if no historical multiplier exists for th (category, festival_label)

Parameters
    origin
    Cutoff week O, only info with week_no <= origin is going to be used

    weekly_df --
    Weekly demand table containing ['sku_id','week_no','weekly_units',
    'is_festive_week','festival_label','price_inr']

    sku_master_df --
        SKU metadata table having ['sku_id', 'category']

    calendar_df--
        ['week_no','week_start','festival_label']

returns

    pd.DataFrame
        Columns--
        ['sku_id','week_no','week_start','festival_label',
          'baseline_units','multiplier','forecast_units',
          'price_inr','value_inr']
    """

def make_forecast(origin,weekly_df,sku_master_df,calendar_df) -> pd.DataFrame:

    hist = weekly_df[weekly_df["week_no"]<=origin].copy()

    # 1-- Compute festive multipliers strictly up to origin
    mult_df = festive_multipliers(origin, hist, sku_master_df)
    mult_lookup={}
    for cat, fest, mult in zip(
        mult_df["category"],mult_df["festival_label"],mult_df["multiplier"],):
        mult_lookup[(cat, fest)] = float(mult)

    # 2-- Latest known price_inr per SKU at or before origin
    latest_prices = (hist.sort_values("week_no")
        .dropna(subset=["price_inr"])
        .groupby("sku_id", as_index=False)["price_inr"]
        .last()
    )
    price_lookup = dict(zip(latest_prices["sku_id"], latest_prices["price_inr"]))

    # 3-- Category lookup
    cat_lookup = dict(zip(sku_master_df["sku_id"], sku_master_df["category"]))

    # 4-- Baseline at O+1 for every SKU (uses only weeks O-11 to O)
    qualifying_skus = []
    for sku_id in hist["sku_id"].unique():
        b_val = baseline(hist, sku_id, origin + 1)
        if pd.notna(b_val):
            qualifying_skus.append((sku_id, b_val))

    # 5-- Calendar rows for the 4-week horizon (O+1 .. O+4)
    horizon_weeks = [origin + h for h in range(1, 5)]
    cal_horizon = calendar_df[calendar_df["week_no"].isin(horizon_weeks)].sort_values(
        "week_no"
    )

    # 6-- Build forecast rows
    records = []
    for wk_raw, wk_start, raw_label in zip(cal_horizon["week_no"],
        cal_horizon["week_start"],cal_horizon["festival_label"],
    ):
        wk = int(wk_raw)
        fest_label = (str(raw_label).strip()
            if pd.notna(raw_label) and str(raw_label).strip() != ""
            else ""
        )

        for sku_id, b_units in qualifying_skus:
            cat = cat_lookup.get(sku_id)
            if fest_label:
                mult = mult_lookup.get((cat, fest_label), 1.0)
            else:
                mult=1.0

            f_units = b_units * mult
            price = float(price_lookup.get(sku_id, np.nan))
            val_inr = f_units * price if pd.notna(price) else np.nan

            records.append(
                {
                    "sku_id": sku_id,"week_no": wk,"week_start": wk_start,
                    "festival_label": fest_label,"baseline_units": b_units,
                    "multiplier": mult,"forecast_units": f_units,
                    "price_inr": price,"value_inr": val_inr,
                }
            )
    cols = [
        "sku_id","week_no","week_start","festival_label","baseline_units",
        "multiplier","forecast_units","price_inr","value_inr",
    ]
    return pd.DataFrame(records, columns=cols)

