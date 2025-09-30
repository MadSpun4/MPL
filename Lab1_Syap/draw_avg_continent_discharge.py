import matplotlib.pyplot as plt

def draw_graph3(df):
    continent_discharge = df.groupby("continent")["average_discharge"].sum()

    plt.figure(figsize=(8,8))
    continent_discharge.plot(
        kind="pie",
        autopct="%1.1f%%",
        startangle=90,
        ylabel="",
        legend=True
    )

    plt.title("Суммарный объем воды рек по континентам")
    plt.show()
