"""
Medical Data Visualizer
-----------------------
Implements:
- Data import and preprocessing (overweight, normalization)
- draw_cat_plot(): categorical plot split by cardio
- draw_heat_map(): correlation heatmap after cleaning

Expected CSV file: medical_examination.csv (same directory)
"""

import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import numpy as np
from typing import Tuple

# 1) Import data
df = pd.read_csv("medical_examination.csv")

# 2) Add 'overweight' column (BMI > 25 -> 1 else 0)
height_m = df["height"] / 100
bmi = df["weight"] / (height_m ** 2)
df["overweight"] = (bmi > 25).astype(int)

# 3) Normalize cholesterol and gluc (0 good, 1 bad)
df["cholesterol"] = (df["cholesterol"] > 1).astype(int)
df["gluc"] = (df["gluc"] > 1).astype(int)


def draw_cat_plot():
    """
    4) Draw the Categorical Plot
    - Melt selected columns into long form
    - Group and count by cardio, variable, value
    - Plot with seaborn.catplot
    Returns
    -------
    fig : matplotlib.figure.Figure
        The catplot figure.
    """
    # 5) Create df_cat with pd.melt
    df_cat = pd.melt(
        df,
        id_vars=["cardio"],
        value_vars=["cholesterol", "gluc", "smoke", "alco", "active", "overweight"],
    )

    # 6) Group and reformat; rename the count column to 'total'
    df_cat = (
        df_cat.groupby(["cardio", "variable", "value"], as_index=False)
        .size()
        .rename(columns={"size": "total"})
    )

    # 7) Create catplot
    g = sns.catplot(
        data=df_cat,
        x="variable",
        y="total",
        hue="value",
        col="cardio",
        kind="bar",
        height=4,
        aspect=1.1,
    )
    g.set_axis_labels("feature", "count")
    g.set_titles("cardio = {col_name}")
    g.despine(left=True)

    # 8) Get the figure
    fig = g.fig

    # 9) Do not modify next two lines (but we will save for convenience)
    fig.savefig("catplot.png", bbox_inches="tight")
    return fig


def draw_heat_map():
    """
    10) Draw the Heat Map
    - Clean data: filter invalid blood pressure and outliers in height/weight (2.5th..97.5th percentiles)
    - Compute correlation matrix
    - Create upper triangle mask
    - Plot heatmap with seaborn.heatmap
    Returns
    -------
    fig : matplotlib.figure.Figure
        The heatmap figure.
    """
    # 11) Clean the data
    df_heat = df.copy()

    # Keep correct blood pressure data
    df_heat = df_heat[df_heat["ap_lo"] <= df_heat["ap_hi"]]

    # Height and weight within 2.5th..97.5th percentiles
    h_low, h_high = df_heat["height"].quantile(0.025), df_heat["height"].quantile(0.975)
    w_low, w_high = df_heat["weight"].quantile(0.025), df_heat["weight"].quantile(0.975)

    df_heat = df_heat[
        (df_heat["height"] >= h_low) & (df_heat["height"] <= h_high) &
        (df_heat["weight"] >= w_low) & (df_heat["weight"] <= w_high)
    ]

    # 12) Correlation matrix
    corr = df_heat.corr(numeric_only=True)

    # 13) Mask for upper triangle
    mask = np.triu(np.ones_like(corr, dtype=bool))

    # 14) Set up matplotlib figure
    fig, ax = plt.subplots(figsize=(12, 9))

    # 15) Plot heatmap
    sns.heatmap(
        corr,
        mask=mask,
        annot=True,
        fmt=".1f",
        center=0,
        square=True,
        linewidths=0.5,
        cbar_kws={"shrink": 0.5},
        ax=ax,
    )

    # 16) Do not modify next two lines (but we will save for convenience)
    fig.savefig("heatmap.png", bbox_inches="tight")
    return fig


if __name__ == "__main__":
    # Helpful for local testing: generate both figures
    draw_cat_plot()
    draw_heat_map()
