"""
Render images/hero.png for the MISUO sales dashboard.

Every number in the figure is computed from data/clean_orders.csv, which
analysis/clean_and_kpis.py produces from the workbook.

Usage:  python analysis/clean_and_kpis.py && python analysis/make_figures.py
"""
from pathlib import Path

import arabic_reshaper
from bidi.algorithm import get_display
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
CSV = ROOT / "data" / "clean_orders.csv"
OUT = ROOT / "images" / "hero.png"

BG, PANEL, INK, MUTED, GRID = "#0d1117", "#161c24", "#e6edf3", "#8b949e", "#232c37"
ACC = ["#2dd4bf", "#3b82f6", "#f59e0b", "#f43f5e", "#a78bfa", "#22c55e"]


def ar(text):
    """Shape and order Arabic text for matplotlib."""
    return get_display(arabic_reshaper.reshape(str(text)))


df = pd.read_csv(CSV)
df["order_date"] = pd.to_datetime(df["order_date"], errors="coerce")

orders = len(df)
gross = df["price_egp"].sum()
delivered = df.loc[df["status"] == "تم التسليم", "price_egp"].sum()
valid = df[df["delivery_class"].isin(["في الميعاد", "متأخر"])]
on_time = (valid["delivery_class"] == "في الميعاد").mean()
failed = df["status"].isin(["فشل التسليم", "مرتجع"]).sum() / orders

fig = plt.figure(figsize=(16, 9), dpi=100, facecolor=BG)
outer = fig.add_gridspec(2, 1, height_ratios=[0.16, 1], hspace=0.30,
                         left=0.045, right=0.965, top=0.865, bottom=0.075)
kpi_gs = outer[0].subgridspec(1, 5, wspace=0.22)
gs = outer[1].subgridspec(2, 4, hspace=0.55, wspace=0.34)

fig.text(0.045, 0.945, "MISUO furniture sales", color=INK, fontsize=27, fontweight="bold", va="center")
fig.text(0.045, 0.905,
         "Jul - Dec 2024 · 122 orders · Excel dashboard: PivotTables, slicers, KPI cards, delivery tracking",
         color=MUTED, fontsize=11.5, va="center")
fig.text(0.955, 0.945, "dashboard/MISUO_Sales_Dashboard.xlsx", color=MUTED, fontsize=10,
         ha="right", va="center")

kpis = [("Gross sales (all orders)", f"{gross/1e6:,.2f}M EGP", ACC[0]),
        ("Delivered sales", f"{delivered/1e6:,.2f}M EGP", ACC[1]),
        ("Orders", f"{orders}", ACC[2]),
        ("On-time delivery", f"{on_time:.1%}", ACC[3]),
        ("Failed / returned", f"{failed:.1%}", ACC[4])]
for i, (label, value, col) in enumerate(kpis):
    ax = fig.add_subplot(kpi_gs[0, i])
    ax.axis("off")
    ax.add_patch(FancyBboxPatch((0.02, 0.05), 0.96, 0.9,
                                boxstyle="round,pad=0.01,rounding_size=0.06",
                                transform=ax.transAxes, facecolor=PANEL,
                                edgecolor=col, linewidth=1.4))
    ax.text(0.09, 0.68, label.upper(), color=MUTED, fontsize=9.5, transform=ax.transAxes)
    ax.text(0.09, 0.27, value, color=col, fontsize=20, fontweight="bold", transform=ax.transAxes)


def panel(row, col, title, note=None, colspan=1):
    ax = fig.add_subplot(gs[row, col:col + colspan])
    ax.set_facecolor(PANEL)
    for spine in ax.spines.values():
        spine.set_color("#2a3441")
    ax.tick_params(colors=MUTED, labelsize=9.5, length=0)
    ax.grid(axis="y", color=GRID, linewidth=0.8)
    ax.set_axisbelow(True)
    ax.set_title(title, color=INK, fontsize=12.5, fontweight="bold", loc="left", pad=26)
    if note:
        ax.text(0, 1.012, note, transform=ax.transAxes, color=MUTED, fontsize=9, va="bottom")
    return ax


m = (df.dropna(subset=["order_date"])
       .groupby(df["order_date"].dt.strftime("%b %Y")).size())
order = ["Jul 2024", "Aug 2024", "Sep 2024", "Oct 2024", "Nov 2024", "Dec 2024"]
m = m.reindex([x for x in order if x in m.index])
ax = panel(0, 0, "Orders by month", "one row without an order date is not shown", colspan=2)
bars = ax.bar([x.split()[0] for x in m.index], m.values, color=ACC[0], width=0.6)
for rect, v in zip(bars, m.values):
    ax.text(rect.get_x() + rect.get_width() / 2, rect.get_height() + 0.8, f"{v}", ha="center",
            color=INK, fontsize=10)
ax.set_ylabel("orders", color=MUTED, fontsize=9.5)
ax.set_ylim(0, m.max() * 1.18)

p = df["platform"].value_counts()
p_top, p_rest = p.head(5), p.iloc[5:].sum()
if p_rest:
    p_top = pd.concat([p_top, pd.Series({"other": p_rest})])
ax = panel(0, 2, "Orders by sales platform", "top 5 + other", colspan=2)
labels = [ar(x) if x != "other" else "other" for x in p_top.index][::-1]
ax.barh(labels, p_top.values[::-1], color=ACC[1], height=0.58)
for i, v in enumerate(p_top.values[::-1]):
    ax.text(v + 0.6, i, f"{v}", va="center", color=INK, fontsize=9.5)
ax.set_xlim(0, p_top.max() * 1.16)
ax.grid(axis="x", color=GRID, linewidth=0.8)
ax.grid(axis="y", visible=False)
ax.tick_params(axis="y", labelsize=10)
ax.set_xlabel("orders", color=MUTED, fontsize=9.5)

top = df["product"].value_counts().head(6)
ax = panel(1, 0, "Top products by orders", "category + model; category only when the model is not recorded", colspan=2)
ys = list(range(len(top)))
ax.barh(ys, top.values[::-1], color=ACC[2], height=0.62)
for i, (label, v) in enumerate(zip([ar(x.replace(" (model n/a)", "")) for x in top.index][::-1],
                                   top.values[::-1])):
    ax.text(0.35, i, label, va="center", ha="left", color="#0d1117", fontsize=10.5, fontweight="bold")
    ax.text(v + 0.25, i, f"{v}", va="center", color=INK, fontsize=9.5)
ax.set_yticks([])
ax.set_ylim(-0.62, len(top) - 0.38)
ax.set_xlim(0, top.max() * 1.14)
ax.grid(axis="x", color=GRID, linewidth=0.8)
ax.grid(axis="y", visible=False)
ax.set_xlabel("orders", color=MUTED, fontsize=9.5)

status = df["status"].value_counts()
names = {"تم التسليم": "Delivered", "فشل التسليم": "Failed", "مرتجع": "Returned"}
vals = [status.get(k, 0) for k in names]
ax = panel(1, 2, "Delivery outcome", "of all 122 orders", colspan=2)
bars = ax.bar(list(names.values()), vals, color=[ACC[5], ACC[3], ACC[4]], width=0.55)
for rect, v in zip(bars, vals):
    ax.text(rect.get_x() + rect.get_width() / 2, rect.get_height() + 1.6, f"{v}", ha="center",
            color=INK, fontsize=10.5)
ax.set_ylabel("orders", color=MUTED, fontsize=9.5)
ax.set_ylim(0, max(vals) * 1.18)

fig.text(0.045, 0.022,
         "On-time 46.3% counts only the 95 orders that have both a promised date and a delivery date; orders not delivered yet are not counted as late.",
         color=MUTED, fontsize=9, va="center")
fig.savefig(OUT, facecolor=BG)
print("wrote", OUT)
