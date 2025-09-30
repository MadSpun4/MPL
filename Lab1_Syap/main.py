import pandas as pd

from draw_average_discharge import draw_graph1
from draw_avg_continent_length import draw_graph2
from draw_avg_continent_discharge import draw_graph3

df = pd.read_csv("instance/rivers_by_discharge.csv")

df.columns = df.columns.str.strip()

df["average_discharge"] = (
    df["average_discharge"]
    .str.replace(",", "")
    .astype(float)
)

df["length_km"] = (
    df["length_km"]
    .str.replace(",", "")
    .astype(float)
)

df["length_miles"] = (
    df["length_miles"]
    .str.replace(",", "")
    .astype(float)
)

df["drainage_area"] = (
    df["drainage_area"]
    .str.replace(",", "")
    .astype(float)
)


draw_graph1(df)
draw_graph2(df)
draw_graph3(df)