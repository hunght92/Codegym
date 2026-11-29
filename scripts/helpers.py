"""Một vài hàm tiện ích dùng chung trong khóa học."""
from pathlib import Path

DATA_DIR = Path(__file__).resolve().parent.parent / "data"


def format_vnd(x, unit=""):
    """Định dạng số tiền kiểu Việt Nam: 1234567 -> '1.234.567 đ'.

    unit: "" (đồng), "tr" (triệu), "ty" (tỷ)
    """
    if unit == "tr":
        return f"{x / 1e6:,.1f} tr".replace(",", "X").replace(".", ",").replace("X", ".")
    if unit == "ty":
        return f"{x / 1e9:,.2f} tỷ".replace(",", "X").replace(".", ",").replace("X", ".")
    return f"{x:,.0f} đ".replace(",", ".")


def load_sales():
    """Đọc orders + products + customers và trả về một DataFrame đã ghép, có cột revenue/profit.

    Dùng cho các bài sau khi bạn đã học xong Bài 08 và muốn bắt đầu nhanh.
    """
    import pandas as pd

    orders = pd.read_csv(DATA_DIR / "orders.csv", parse_dates=["order_date"])
    products = pd.read_csv(DATA_DIR / "products.csv")
    customers = pd.read_csv(DATA_DIR / "customers.csv", parse_dates=["signup_date"])
    df = (orders
          .merge(products.drop(columns="unit_price"), on="product_id", how="left")
          .merge(customers, on="customer_id", how="left"))
    df["revenue"] = df["quantity"] * df["unit_price"] * (1 - df["discount"])
    df["cost"] = df["quantity"] * df["unit_cost"]
    df["profit"] = df["revenue"] - df["cost"]
    return df
