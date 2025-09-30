import matplotlib.pyplot as plt

def draw_graph2(df):
    avg_length = df.groupby("continent")["length_km"].mean()

    plt.figure(figsize=(8,8))
    avg_length.plot(
        kind="pie",
        autopct="%1.1f%%",
        startangle=90,
        ylabel="",
        legend=True,
    )

    plt.title("Средняя длина рек по континентам")
    plt.show()