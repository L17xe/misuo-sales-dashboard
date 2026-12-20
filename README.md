# MISUO Sales Dashboard (Excel)

![Excel](https://img.shields.io/badge/Excel-PivotTables%20%7C%20slicers%20%7C%20KPI%20cards-217346)
![Python](https://img.shields.io/badge/Python-pandas%20cross--check-3776ab)
![data](https://img.shields.io/badge/orders-122%20%28Jul%20to%20Dec%202024%29-6b7280)

![MISUO sales dashboard](images/hero.png)

*KPI cards and charts rendered from the cleaned order data by `analysis/make_figures.py`. The interactive dashboard itself is the Excel file in `dashboard/`.*

## What it is

An interactive Excel dashboard built for **MISUO**, an Egyptian furniture business selling beds, sofas and tables. It covers 122 real orders from July to December 2024: data cleaning, PivotTables, slicers, KPI cards and delivery tracking, all in Excel, with a pandas script that recomputes the KPIs independently.

## The question it answers

> Which products sell the most and the least, and how well are orders delivered?

## Key numbers

| KPI | Value | Definition |
|---|---|---|
| Gross sales | 1,262,666 EGP | sum of price across **all** orders, including failed and returned ones |
| Delivered sales | 1,028,137 EGP | only orders with status "delivered", about 19% lower |
| Orders | 122 | rows with an order date or a price |
| Average selling price | ~10,435 EGP | over the 121 orders that have a price |
| On-time delivery | 46.3% | on time ÷ (on time + late), over the 95 orders that have both a promised date and a delivery date |
| Failed / returned | 16.4% | 19 failed plus 1 returned order |

Charts: sales by month, orders by governorate, platform, best seller, best fabric colour and delivery status. Slicers: governorate, sales platform, customer type.

## Key findings

- **Beds drive the business:** 85 of 122 orders (70%) and about 66% of sales. King-size models lead; the top model has 20 orders and about 223K EGP.
- **One marketplace dominates:** Homzmart brings 76 orders (62%) and about 68% of sales. Cairo and Giza together are 81% of orders.
- **Individuals are the core customers:** 87 orders and about 74% of sales; 35 orders come from companies.
- **September 2024 is a spike:** 62 orders, about half of all orders, in a single month.
- **Delivery is the weak spot:** fewer than half of the valid-dated orders arrive on time, and 1 in 6 orders fails or is returned.

## The Excel dashboard

![The dashboard as it looks in Excel](images/dashboard.png)

*The dashboard sheet in Excel, with the slicers that filter by governorate, platform and customer type.*

## Data cleaning (what I did)

- Trimmed stray spaces in text fields, which were splitting the same value into several PivotTable items.
- Built a formula column (`تصنيف حالة التسليم`) that classifies each order: on time, late, not delivered yet, failed, invalid date, or empty row.
- Handled missing values explicitly: 1 row without an order date, 1 row without a price, 6 "delivered" orders without a delivery date, and 39 rows with an unknown model name (kept and labelled, not dropped).
- Removed the on-time distortion: orders not delivered yet, or with invalid dates, are **not** counted as late.
- **Anonymized** customer names (`عميل 001` ...) and delivery-person names before publishing.

## Known data issues

Left as they are because the source is ambiguous:

- The model names **كيفنج** and **كينج** look like the same product spelled two ways.
- A number of orders have no fabric colour.
- Prices are in Egyptian pounds (EGP).
- Slicers need desktop Excel 2010 or later; they do not work in Excel Online or LibreOffice.

## Run the checks

```bash
pip install -r requirements.txt
python analysis/clean_and_kpis.py   # clean the orders, export data/clean_orders.csv, print the KPIs
python analysis/make_figures.py     # rebuild images/hero.png from the cleaned data
```

## Repo structure

```
misuo-sales-dashboard/
├── dashboard/MISUO_Sales_Dashboard.xlsx   the dashboard (open in desktop Excel for slicers)
├── analysis/clean_and_kpis.py             cleaning and KPI cross-check in pandas
├── analysis/make_figures.py               renders images/hero.png
├── data/clean_orders.csv                  cleaned, anonymized orders
├── images/hero.png                        figure used at the top of this README
├── images/dashboard.png                   screenshot of the dashboard in Excel
├── requirements.txt
└── README.md
```

## Data

Order records from the business, anonymized before publishing. This is not a public dataset.

## Tools

Excel (PivotTables, slicers, GETPIVOTDATA, formulas, charts) · Python (pandas, matplotlib)

## Author

**Mohamed Ahmed Mansour**, Computer Science student at AASTMT, data analysis and data engineering.
