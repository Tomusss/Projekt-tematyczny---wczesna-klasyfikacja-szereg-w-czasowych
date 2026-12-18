from pathlib import Path

import matplotlib.pyplot as plt


output = Path("materialy")

COLORS = {
    "CALIMERA": "#F08080",
    "TEASER": "#87CEEB",
    "Proba": "#E9967A",
    "Proba (MiniRocket)": "#AFEEEE",
    "Proba (WEASEL)": "#CD5C5C",
    "ECTS": "#6495ED",
}


def scatter_trafnosc_szereg(data, filename, title):
    """trafnosc i wczesnosc duze punkty to srednie"""
    fig, ax = plt.subplots(figsize=(6, 4))
    for variant, group in data.groupby("Wariant", sort=False):
        color = COLORS[variant]
        ax.scatter(group["Szereg [%]"], group["Trafność [%]"], color=color, alpha=0.3, s=25)
        ax.scatter(group["Szereg [%]"].mean(), group["Trafność [%]"].mean(), color=color,
                   s=130, edgecolor="black", label=variant, zorder=3)
    ax.set_xlabel("Wykorzystana część szeregu [%]")
    ax.set_ylabel("Trafność [%]")
    ax.set_title(title)
    ax.grid(alpha=0.3)
    ax.legend(fontsize=8)
    fig.savefig(output / f"{filename}.pdf", bbox_inches="tight")
    plt.show()


def bar_po_zbiorach(data, value, ylabel, filename):
    """slupki dla zbiorow i metod"""
    variants = data["Wariant"].drop_duplicates().tolist()
    table = data.pivot(index="dataset", columns="Wariant", values=value)[variants]
    fig, ax = plt.subplots(figsize=(8, 4))
    table.plot.bar(ax=ax, width=0.8, color=[COLORS[v] for v in variants])
    ax.set_xlabel("")
    ax.set_ylabel(ylabel)
    ax.grid(axis="y", alpha=0.3)
    ax.legend(fontsize=8, ncol=2)
    plt.xticks(rotation=30, ha="right")
    fig.savefig(output / f"{filename}.pdf", bbox_inches="tight")
    plt.show()
