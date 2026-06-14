import geopandas as gpd

preds = gpd.read_file("output/predictions.geojson")

for p in ["1177", "1763", "1966"]:
    match = preds[preds["plot_number"].astype(str) == p]
    print(p, "->", len(match))