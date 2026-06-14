import geopandas as gpd

plots = gpd.read_file("data/input.geojson")

count = plots["plot_number"].astype(str).str.contains("1763").sum()

print("Matches:", count)