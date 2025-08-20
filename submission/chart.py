"""
Seaborn lineplot: Monthly Revenue Trend by Customer Segment (synthetic)
- Generates realistic seasonal revenue by segment
- Saves a 512x512 PNG for executive-ready presentations
"""
import seaborn as sns
import matplotlib.pyplot as plt
import pandas as pd
import numpy as np
import matplotlib as mpl

def make_data(seed: int = 42) -> pd.DataFrame:
    rng = np.random.default_rng(seed)
    dates = pd.date_range("2024-01-01", periods=24, freq="MS")  # Jan 2024 .. Dec 2025
    segments = ["Gold", "Silver", "Bronze"]
    rows = []
    for seg in segments:
        base = {"Gold": 3.0, "Silver": 2.0, "Bronze": 1.4}[seg] * 1e6
        noise_scale = {"Gold": 0.06, "Silver": 0.08, "Bronze": 0.10}[seg]
        growth = {"Gold": 0.08, "Silver": 0.06, "Bronze": 0.04}[seg]  # annual growth
        for i, d in enumerate(dates):
            m = d.month
            season = 0.0
            # Seasonality: festival Q4 + back-to-school Aug/Sep + dip in Apr
            if m in (11, 12):
                season += 0.25
            if m in (8, 9):
                season += 0.12
            if m == 4:
                season -= 0.10
            trend = (1 + growth * (i / 12.0))
            revenue = base * trend * (1 + season) * (1 + rng.normal(0, noise_scale))
            rows.append((d, seg, revenue))
    df = pd.DataFrame(rows, columns=["month", "segment", "revenue"])
    return df

def main() -> None:
    df = make_data()

    # Professional styling
    sns.set_style("whitegrid")
    sns.set_context("talk")  # presentation-friendly
    palette = sns.color_palette("deep")

    # Exact 512x512 output: figsize(8,8) with dpi=64 -> 512px. Avoid bbox_inches='tight' to keep exact size.
    plt.figure(figsize=(8, 8))
    ax = sns.lineplot(
        data=df, x="month", y="revenue",
        hue="segment", marker="o", linewidth=2.0, palette=palette, ci=None
    )

    ax.set_title("Monthly Revenue by Customer Segment (Jan 2024–Dec 2025)", pad=12)
    ax.set_xlabel("Month")
    ax.set_ylabel("Revenue (USD)")
    ax.legend(title="Segment", loc="upper left")

    # Format y-axis as millions
    ax.yaxis.set_major_formatter(mpl.ticker.FuncFormatter(lambda x, pos: f"${x/1e6:.1f}M"))

    # Nice monthly labels
    ax.xaxis.set_major_locator(mpl.dates.MonthLocator(interval=2))
    ax.xaxis.set_major_formatter(mpl.dates.DateFormatter("%b %Y"))
    plt.xticks(rotation=45, ha="right")

    # Save with exact pixel size
    plt.savefig("chart.png", dpi=64)  # DO NOT use bbox_inches='tight' to preserve 512x512 size
    plt.close()

if __name__ == "__main__":
    main()
