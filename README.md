# MISUO Sales Dashboard (Excel)

An interactive Excel dashboard built for **MISUO**, an Egyptian furniture business (beds, sofas, tables), answering one question:

> **Which products sell the most and the least, and how well are orders delivered?**

Built from ~120 real orders (Jul – Dec 2024): data cleaning, PivotTables, slicers and KPI cards, all in Excel. A small Python script re-computes the KPIs independently as a cross-check.

<!-- Add a screenshot of the dashboard here: images/dashboard.png -->
![Dashboard](images/dashboard.png)

## KPIs on the dashboard

| KPI | Value | Definition |
|---|---|---|
| Gross sales | 1,262,666 EGP | Sum of price across **all** orders (includes failed/returned) |
| Delivered sales | 1,028,137 EGP | Only orders with status "delivered" (about 19% lower) |
| Orders | 122 | Rows with an order date or price |
| Avg. selling price | ~10,435 EGP | Over the 121 orders that have a price |
| On-time delivery | 46.3% | On time ÷ (on time + late), only orders with a valid promised date and delivery date (95 orders) |
| Failed / returned | 16.4% | 19 failed + 1 returned order |

Charts: sales by month, orders by governorate, platform, best seller, best fabric colour, delivery status breakdown. Slicers: governorate, sales platform, customer type.

## Key findings

- **Beds drive the business:** 85 of 122 orders (70%) and about 66% of sales. King-size models lead (the top model has 20 orders, ~223K EGP).
- **One marketplace dominates:** Homzmart brings 76 orders (62%) and about 68% of sales; Cairo + Giza are 81% of orders.
- **Individuals are the core customers:** 87 orders and about 74% of sales; 35 orders come from companies.
- **September 2024 is a spike:** 62 orders (about half of all orders) in a single month.
- **Delivery is the weak spot:** fewer than half of the valid-dated orders arrive on time, and 1 in 6 orders fails or is returned.

## Data cleaning (what I did)

- Trimmed stray spaces in text fields, which were splitting the same value into several PivotTable items.
- Built a formula column (`تصنيف حالة التسليم`) that classifies each order: on time / late / not delivered yet / failed / invalid date / empty row.
- Handled missing values explicitly: 1 row without an order date, 1 row without a price, 6 "delivered" orders without a delivery date, and 39 rows with an unknown model name (kept and labelled, not dropped).
- Removed the on-time distortion: orders not yet delivered or with invalid dates are **not** counted as late.
- **Anonymized** customer names (`عميل 001`...) and delivery-person names before publishing.

Known data issues I did not "fix" because the source is ambiguous: the model names **كيفنج** and **كينج** look like the same product spelled two ways, and a number of orders have no fabric colour.

## Repo structure

```
dashboard/MISUO_Sales_Dashboard.xlsx   # the dashboard (open in desktop Excel for slicers)
analysis/clean_and_kpis.py             # cleaning + KPI cross-check in pandas
data/clean_orders.csv                  # cleaned, anonymized orders
images/dashboard.png                   # screenshot
```

## Run the check

```bash
pip install -r requirements.txt
python analysis/clean_and_kpis.py
```

## Tools

Excel (PivotTables, slicers, GETPIVOTDATA, formulas) · Python (pandas)

## Notes

- Slicers need **desktop Excel 2010+**; they will not work in Excel Online or LibreOffice.
- Prices are in Egyptian pounds (EGP).
- Customer and delivery-person names are anonymized; the data is otherwise unchanged.

## Author

**Mohamed Ahmed Mansour**, Computer Science student & data engineering trainee.
