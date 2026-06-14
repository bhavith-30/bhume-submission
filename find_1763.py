import geopandas as gpd

plots = gpd.read_file("data/34855_vadnerbhairav_chandavad_nashik/input.geojson")

match = plots[plots["plot_number"].astype(str) == "1763"]

print("Matches:", len(match))

if len(match):
    print(match.iloc[0])