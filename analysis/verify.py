"""Reproduce the Shopify order-value findings and charts."""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]


def chart(filename, title, label, values, currency=True):
    fig, ax = plt.subplots(figsize=(8, 3))
    bars = ax.barh(list(values), list(values.values()), color="#28647e")
    labels = [f"${v:,.2f}" if currency else f"{v:.1f}%" for v in values.values()]
    ax.bar_label(bars, labels=labels, padding=4)
    ax.set(title=title, xlabel=label, xlim=(0, max(values.values()) * 1.25))
    fig.tight_layout()
    fig.savefig(ROOT / "charts" / filename, metadata={"Date": None})
    plt.close(fig)


def main():
    orders = pd.read_excel(ROOT / "Shopify.xlsx")
    assert orders["order_id"].is_unique
    assert orders[["order_amount", "total_items"]].gt(0).all().all()
    amount = orders["order_amount"]
    # Order-weighted mean and median answer different reporting questions.
    mean, median = amount.mean(), amount.median()
    print(f"{len(orders):,} orders; {orders.shop_id.nunique()} shops")
    print(f"Mean: {mean:.2f}; median: {median:.2f}")
    plt.rcParams.update({"svg.hashsalt": "shopify-aov", "svg.fonttype": "none"})
    chart("order-value.svg", "Mean and median order value", "Dollars per order",
          {"Median order": median, "Mean order": mean})

    # Separate high quantities from high prices using each shop's order grain.
    bulk = orders.shop_id.eq(42) & orders.total_items.eq(2000)
    premium = orders.shop_id.eq(78)
    groups = {"Shop 42 bulk orders": bulk, "Shop 78 orders": premium}
    shares = {"All other orders": 100 * amount[~(bulk | premium)].sum() / amount.sum()}
    units = {}
    for name, mask in groups.items():
        subset = orders.loc[mask]
        revenue = subset.order_amount.sum()
        units[name] = revenue / subset.total_items.sum()
        shares[name] = 100 * revenue / amount.sum()
        print(f"{name}: {len(subset)} orders, ${revenue:,.0f}, "
              f"{shares[name]:.2f}% of total, ${units[name]:,.2f} per item")
    print(f"Combined revenue share: {shares['Shop 42 bulk orders'] + shares['Shop 78 orders']:.2f}%")
    chart("revenue-concentration.svg", "Share of recorded order value", "Percentage of total", shares, False)
    chart("implied-item-value.svg", "Recorded order value per item", "Dollars per item", units)


if __name__ == "__main__":
    main()
