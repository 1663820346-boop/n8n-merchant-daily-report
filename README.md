# 📊 n8n Merchant Daily Report · 商家订单自动日报

![License](https://img.shields.io/badge/license-MIT-green)
![n8n](https://img.shields.io/badge/n8n-workflow-FF6D5A)
![Python](https://img.shields.io/badge/python-3.8%2B-blue)
![No dependencies](https://img.shields.io/badge/dependencies-none-brightgreen)

**Stop adding up today's orders by hand.** This template turns a small shop's daily orders into a clean sales report — revenue, order count, average ticket, refunds, peak hour and product ranking — and pushes it to WeCom / Feishu automatically every evening.

**别再手工汇总订单了。** 每天晚上自动把小店的订单汇总成一份日报：营业额、有效订单、客单价、退款、高峰时段、商品排行，自动推送到企业微信 / 飞书。

## ✨ Features 功能亮点

- 🧾 One-click n8n workflow: schedule → fetch orders → aggregate → push
  一键导入的 n8n 工作流：定时 → 拉订单 → 汇总 → 推送
- 🐍 Zero-dependency Python version for CSV exports (POS / 美团 / 饿了么后台导出即可)
  零依赖 Python 版，收银系统导出的 CSV 直接跑
- 💬 Markdown report ready for WeCom / Feishu / DingTalk webhooks
  Markdown 日报，企业微信 / 飞书 / 钉钉机器人开箱即用
- 🚫 Refunded & cancelled orders excluded from revenue automatically
  退款、取消单自动剔除，不虚增营业额

## 🚀 Quick start 快速开始

### Option A: Python (30 seconds)

```bash
git clone https://github.com/1663820346-boop/n8n-merchant-daily-report.git
cd n8n-merchant-daily-report
python3 daily_report.py sample_orders.csv
```

### Option B: n8n workflow

1. In n8n, **Workflows → Import from File**, choose `workflow.json`
2. Replace the order API URL with your POS / shop backend endpoint
3. Replace `YOUR_WEBHOOK_KEY` with your WeCom group-bot webhook key
4. Activate — the report lands in your group chat every day at 21:00

在 n8n 里导入 `workflow.json`，把订单接口和企业微信机器人 webhook 换成你自己的，激活即可，每天 21:00 自动推送。

## 📋 Sample output 示例输出

```markdown
# 📊 Daily Sales Report · 2026-12-13

- **Revenue 营业额**: ¥312.00
- **Paid orders 有效订单**: 10 (units sold 售出件数: 19)
- **Avg. order value 客单价**: ¥31.20
- **Refunds 退款**: 1 orders, ¥15.00
- **Peak hour 高峰时段**: 08:00

## Top products 商品排行

| Product 商品 | Orders 单量 | Units 件数 | Revenue 营业额 |
|---|---:|---:|---:|
| 牛角包 | 3 | 9 | ¥108.00 |
| 招牌拿铁 | 4 | 5 | ¥90.00 |
| 抹茶蛋糕 | 2 | 3 | ¥84.00 |
| 美式咖啡 | 1 | 2 | ¥30.00 |
```

## 🗂 CSV format 数据格式

| Column 列 | Example 示例 | Notes 说明 |
|---|---|---|
| `order_id` | A1001 | any unique id |
| `time` | 2026-12-13 08:12 | `YYYY-MM-DD HH:MM` |
| `product` | 招牌拿铁 | product name |
| `qty` | 2 | units |
| `amount` | 36.00 | line total |
| `status` | paid | `paid` / `refunded` / `cancelled` |

Filter a single day: `python3 daily_report.py orders.csv --date 2026-12-13`

## 🎯 Who is this for 适用场景

Coffee shops, bakeries, milk-tea stands, small e-commerce sellers — anyone who closes the day by screenshot-ing the POS and doing mental math.
咖啡店、烘焙店、奶茶店、小电商卖家——所有每天打烊还要对着收银机算账的人。

## 📄 License

MIT — free to use, modify and sell services on top of it.
