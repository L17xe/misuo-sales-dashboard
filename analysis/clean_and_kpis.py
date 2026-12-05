"""
MISUO Sales Dashboard - cleaning + KPI check
Reads the (anonymized) Excel workbook, cleans the orders table,
exports data/clean_orders.csv and prints the dashboard KPIs so the
Excel numbers can be cross-checked independently.

Usage:  python analysis/clean_and_kpis.py
"""
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
XLSX = ROOT / "dashboard" / "MISUO_Sales_Dashboard.xlsx"
OUT = ROOT / "data" / "clean_orders.csv"

COLS = {
    "أسم العميل": "customer",
    "نوع العميل": "customer_type",
    "المحافظة": "governorate",
    "منصة البيع": "platform",
    "النوع": "category",
    "الاسم": "model",
    "لون القماش": "fabric_color",
    "سعر البيع": "price_egp",
    "طريقه الدفع": "payment_method",
    "ميعاد الطلب": "order_date",
    "ميعاد التسليم": "promised_date",
    "تاريخ التسليم": "delivery_date",
    "تصنيف حالة التسليم": "delivery_class",
    "الحالة": "status",
}
UNKNOWN = "غير معرف"


def load() -> pd.DataFrame:
    df = pd.read_excel(XLSX, sheet_name="data_resources")
    df.columns = [str(c).strip() for c in df.columns]

    for c in df.columns:
        df[c] = df[c].map(lambda v: v.strip() if isinstance(v, str) else v)
    return df


def clean(df: pd.DataFrame) -> pd.DataFrame:
    df = df.rename(columns=COLS)[list(COLS.values())].copy()

    df = df[df["order_date"].notna() | df["price_egp"].notna()]
    
    for c in ("model", "fabric_color"):
        df[c] = df[c].fillna(UNKNOWN)
    df["product"] = df["category"] + " " + df["model"].where(df["model"] != UNKNOWN, "(model n/a)")
    df["order_month"] = df["order_date"].dt.to_period("M").astype(str)
    return df.reset_index(drop=True)


def kpis(df: pd.DataFrame) -> None:
    delivered = df[df["status"] == "تم التسليم"]
    valid = df[df["delivery_class"].isin(["في الميعاد", "متأخر"])]
    print(f"Orders                     : {len(df)}")
    print(f"Gross sales (all orders)   : {df['price_egp'].sum():,.0f} EGP")
    print(f"Delivered sales only       : {delivered['price_egp'].sum():,.0f} EGP")
    print(f"Avg selling price          : {df['price_egp'].mean():,.0f} EGP  (priced orders: {df['price_egp'].notna().sum()})")
    print(f"On-time rate (valid dates) : {(valid['delivery_class'] == 'في الميعاد').mean():.1%}  ({len(valid)} orders)")
    print(f"Failed / returned          : {(df['status'] != 'تم التسليم').sum()} orders "
          f"({(df['status'] != 'تم التسليم').mean():.1%})")
    print("\nTop 5 products by orders:")
    print(df.groupby("product").agg(orders=("product", "size"), sales=("price_egp", "sum"))
            .sort_values("orders", ascending=False).head(5).to_string())
    print("\nBottom 5 products by orders (min. 1):")
    print(df.groupby("product").agg(orders=("product", "size"), sales=("price_egp", "sum"))
            .sort_values(["orders", "sales"]).head(5).to_string())


if __name__ == "__main__":
    data = clean(load())
    OUT.parent.mkdir(exist_ok=True)
    data.to_csv(OUT, index=False, encoding="utf-8-sig")
    print(f"Saved {len(data)} rows -> {OUT.relative_to(ROOT)}\n")
    kpis(data)
