
import numpy as np
import pandas as pd
from forecast import make_forecast

def ape(actual, forecast):
    return np.where((actual.notna()) & (actual > 0) & (forecast.notna()),
        np.abs(forecast - actual) / actual,np.nan,)

def run_backtest(origins=(94, 113, 134)):
    weekly_df = pd.read_csv("data/weekly_demand.csv")
    sku_master_df = pd.read_csv("data/sku_master.csv")
    calendar_df = pd.read_csv("data/calendar.csv")
    cal_weekly = calendar_df[["week_no", "week_start", "festival_label"]].drop_duplicates()

    actuals = weekly_df[["sku_id", "week_no", "weekly_units"]].copy()

    frames = []
    for origin in origins:
        fc = make_forecast(origin, weekly_df, sku_master_df, cal_weekly)
        fc.insert(0, "origin", origin)
        frames.append(fc)

    bt = pd.concat(frames, ignore_index=True)

    bt = bt.merge(actuals, on=["sku_id", "week_no"], how="left")

    bt["baseline_forecast"]= bt["baseline_units"]

    bt["ape_model"]= ape(bt["weekly_units"], bt["forecast_units"])
    bt["ape_baseline"] = ape(bt["weekly_units"], bt["baseline_forecast"])

    return bt
