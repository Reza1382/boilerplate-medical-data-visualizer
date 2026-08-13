import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns

# loading data set
df = pd.read_csv("medical_examination.csv")

# calculating BMI and determine overweight persons
df["overweight"] = df["weight"] / (df["height"] / 100) ** 2
df["overweight"] = df["overweight"].map(lambda x: 1 if x > 25 else 0)

# normalize cholesterol and glucose
df["cholesterol"] = df["cholesterol"].map(lambda x: 1 if x > 1 else 0)
df["gluc"] = df["gluc"].map(lambda x: 1 if x > 1 else 0)


def draw_cat_plot():
    # using pandas melt method to convert data to long form
    df_cat = pd.melt(
        frame=df,
        id_vars=["cardio"],
        value_vars=["cholesterol", "gluc", "smoke", "alco", "active", "overweight"],
    )

    # grouping by cardio, variable & value
    df_cat = df_cat.groupby(
        by=["cardio", "variable", "value"], as_index=False
    ).value_counts()
    df_cat = df_cat.rename(columns={"count": "total"})

    # saving the bar plot
    fig = sns.catplot(
        data=df_cat, x="variable", y="total", hue="value", col="cardio",col_wrap=2, kind="bar"
    )
    fig.savefig("catplot.png")
    return fig


# 10
def draw_heat_map():
    # 11
    df_heat = df_heat = df[
        (df["ap_lo"] <= df["ap_hi"])
        & (df["height"] >= df["height"].quantile(0.025))
        & (df["height"] <= df["height"].quantile(0.975))
        & (df["weight"] >= df["weight"].quantile(0.025))
        & (df["weight"] <= df["weight"].quantile(0.975))
    ]

    # 12
    corr = df_heat.corr()

    # 13
    mask = np.triu(np.ones_like(corr, dtype=bool))

    # 14
    fig, ax = plt.subplots(figsize=(12, 12))

    # 15
    sns.heatmap(data=corr, mask=mask, annot=True,fmt=".1f", ax=ax)
    # 16
    fig.savefig("heatmap.png")
    return fig


