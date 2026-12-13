#!/usr/bin/env python3
"""Generate a daily sales report for a small merchant from a CSV of orders.

Usage:
    python3 daily_report.py sample_orders.csv
    python3 daily_report.py orders.csv --date 2026-12-13 --format markdown

CSV columns: order_id,time,product,qty,amount,status
status: paid / refunded / cancelled (only `paid` counts toward revenue)
"""
import argparse
import csv
import sys
from collections import Counter, defaultdict


def load_orders(path):
    with open(path, newline="", encoding="utf-8-sig") as f:
        return list(csv.DictReader(f))


def build_report(orders, date=None):
    if date:
        orders = [o for o in orders if o["time"].startswith(date)]
    paid = [o for o in orders if o["status"].strip().lower() == "paid"]
    refunded = [o for o in orders if o["status"].strip().lower() == "refunded"]
    revenue = sum(float(o["amount"]) for o in paid)
    refund_total = sum(float(o["amount"]) for o in refunded)
    units = sum(int(o["qty"]) for o in paid)

    by_product = defaultdict(lambda: {"orders": 0, "units": 0, "revenue": 0.0})
    for o in paid:
        p = by_product[o["product"]]
        p["orders"] += 1
        p["units"] += int(o["qty"])
        p["revenue"] += float(o["amount"])
    top = sorted(by_product.items(), key=lambda kv: -kv[1]["revenue"])

    by_hour = Counter(o["time"][11:13] for o in paid)
    peak_hour = max(by_hour.items(), key=lambda kv: kv[1])[0] if by_hour else "--"

    lines = []
    title_date = date or (orders[0]["time"][:10] if orders else "today")
    lines.append(f"# 📊 Daily Sales Report · {title_date}")
    lines.append("")
    lines.append(f"- **Revenue 营业额**: ¥{revenue:,.2f}")
    lines.append(f"- **Paid orders 有效订单**: {len(paid)} (units sold 售出件数: {units})")
    lines.append(f"- **Avg. order value 客单价**: ¥{revenue / len(paid):,.2f}" if paid else "- **Avg. order value 客单价**: ¥0.00")
    lines.append(f"- **Refunds 退款**: {len(refunded)} orders, ¥{refund_total:,.2f}")
    lines.append(f"- **Peak hour 高峰时段**: {peak_hour}:00")
    lines.append("")
    lines.append("## Top products 商品排行")
    lines.append("")
    lines.append("| Product 商品 | Orders 单量 | Units 件数 | Revenue 营业额 |")
    lines.append("|---|---:|---:|---:|")
    for name, s in top:
        lines.append(f"| {name} | {s['orders']} | {s['units']} | ¥{s['revenue']:,.2f} |")
    return "\n".join(lines)


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("csv_path")
    ap.add_argument("--date", help="only include orders on YYYY-MM-DD")
    args = ap.parse_args()
    orders = load_orders(args.csv_path)
    if not orders:
        print("No orders found.", file=sys.stderr)
        sys.exit(1)
    print(build_report(orders, args.date))


if __name__ == "__main__":
    main()
