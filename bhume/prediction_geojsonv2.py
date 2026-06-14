import pandas as pd

preds_df = gpd.GeoDataFrame(predictions)

print("Contains 1177:",
      (preds_df["plot_number"].astype(str) == "1177").sum())

print("Contains 1763:",
      (preds_df["plot_number"].astype(str) == "1763").sum())

print("Contains 1966:",
      (preds_df["plot_number"].astype(str) == "1966").sum())