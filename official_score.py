import geopandas as gpd

preds = gpd.read_file("output/predictions.geojson")

print(preds.columns)
print(len(preds))
print(preds.head())