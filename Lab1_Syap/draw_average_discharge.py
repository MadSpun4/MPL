import matplotlib.pyplot as plt

def draw_graph1(df):
    top10 = df.nlargest(10, "average_discharge")

    plt.figure(figsize=(10,6))
    plt.bar(top10["river"], top10["average_discharge"])
    plt.xticks(rotation=45)
    plt.ylabel("Средний расход (м³/с)")
    plt.title("Топ-10 рек по среднему расходу воды")
    plt.tight_layout()
    plt.show()