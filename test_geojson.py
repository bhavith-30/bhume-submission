import geopandas as gpd

gdf = gpd.read_file("output/predictions.geojson")

print("Rows:", len(gdf))
print(gdf.columns)