from __future__ import annotations

import csv
from collections import defaultdict
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DATA_PATH = ROOT / "data" / "sales_data.csv"
OUTPUTS_DIR = ROOT / "outputs"
SUMMARY_PATH = OUTPUTS_DIR / "sales_summary_by_region.csv"
REPORT_PATH = OUTPUTS_DIR / "analysis_report.md"


def parse_row(row: dict[str, str]) -> dict[str, object]:
    units = int(row["units"])
    unit_price = float(row["unit_price"])
    discount_pct = float(row["discount_pct"])
    gross_revenue = units * unit_price
    net_revenue = gross_revenue * (1 - discount_pct)

    return {
        **row,
        "units": units,
        "unit_price": unit_price,
        "discount_pct": discount_pct,
        "order_date": datetime.strptime(row["order_date"], "%Y-%m-%d").date(),
        "gross_revenue": round(gross_revenue, 2),
        "net_revenue": round(net_revenue, 2),
    }


def load_data() -> list[dict[str, object]]:
    rows: list[dict[str, object]] = []
    with DATA_PATH.open("r", newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            rows.append(parse_row(row))
    return rows


def summarize_by_region(rows: list[dict[str, object]]) -> list[dict[str, object]]:
    stats: dict[str, dict[str, float]] = defaultdict(lambda: {"orders": 0, "units": 0, "net_revenue": 0.0})

    for row in rows:
        region = str(row["region"])
        stats[region]["orders"] += 1
        stats[region]["units"] += int(row["units"])
        stats[region]["net_revenue"] += float(row["net_revenue"])

    summary = []
    for region, values in sorted(stats.items()):
        summary.append(
            {
                "region": region,
                "orders": int(values["orders"]),
                "units": int(values["units"]),
                "net_revenue": round(values["net_revenue"], 2),
            }
        )
    return summary


def top_products(rows: list[dict[str, object]], n: int = 5) -> list[tuple[str, float]]:
    revenue_by_product: dict[str, float] = defaultdict(float)
    for row in rows:
        product = str(row["product"])
        revenue_by_product[product] += float(row["net_revenue"])

    return sorted(revenue_by_product.items(), key=lambda x: x[1], reverse=True)[:n]


def write_region_summary_csv(summary: list[dict[str, object]]) -> None:
    OUTPUTS_DIR.mkdir(parents=True, exist_ok=True)
    with SUMMARY_PATH.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=["region", "orders", "units", "net_revenue"])
        writer.writeheader()
        writer.writerows(summary)


def write_report(rows: list[dict[str, object]], summary: list[dict[str, object]], top5: list[tuple[str, float]]) -> None:
    total_orders = len(rows)
    total_units = sum(int(r["units"]) for r in rows)
    total_revenue = round(sum(float(r["net_revenue"]) for r in rows), 2)
    avg_order_value = round(total_revenue / total_orders, 2)

    best_region = max(summary, key=lambda x: float(x["net_revenue"]))
    worst_region = min(summary, key=lambda x: float(x["net_revenue"]))

    lines = [
        "# Sales Analysis Report",
        "",
        "## KPI Overview",
        f"- Total orders: **{total_orders}**",
        f"- Total units sold: **{total_units}**",
        f"- Total net revenue: **${total_revenue:,.2f}**",
        f"- Average order value (AOV): **${avg_order_value:,.2f}**",
        "",
        "## Regional Performance",
        f"- Best region by revenue: **{best_region['region']}** (${float(best_region['net_revenue']):,.2f})",
        f"- Lowest region by revenue: **{worst_region['region']}** (${float(worst_region['net_revenue']):,.2f})",
        "",
        "### Revenue by Region",
        "| Region | Orders | Units | Net Revenue |",
        "|---|---:|---:|---:|",
    ]

    for item in summary:
        lines.append(
            f"| {item['region']} | {item['orders']} | {item['units']} | ${float(item['net_revenue']):,.2f} |"
        )

    lines.extend(["", "## Top 5 Products by Revenue", "| Product | Net Revenue |", "|---|---:|"])
    for product, revenue in top5:
        lines.append(f"| {product} | ${revenue:,.2f} |")

    lines.extend(
        [
            "",
            "## Recommendations",
            "1. Double down on high-performing product categories in top regions using targeted promotions.",
            "2. Review discount strategy in lower-performing regions to protect margin while improving conversions.",
            "3. Investigate cross-sell opportunities for top products through online channel bundles.",
        ]
    )

    OUTPUTS_DIR.mkdir(parents=True, exist_ok=True)
    REPORT_PATH.write_text("\n".join(lines), encoding="utf-8")


def main() -> None:
    rows = load_data()
    summary = summarize_by_region(rows)
    top5 = top_products(rows)
    write_region_summary_csv(summary)
    write_report(rows, summary, top5)
    print("Analysis complete.")
    print(f"- Summary CSV: {SUMMARY_PATH}")
    print(f"- Report: {REPORT_PATH}")


if __name__ == "__main__":
    main()
