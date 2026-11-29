"""
Sinh bộ dữ liệu mẫu cho khóa học (dữ liệu giả lập, seed cố định nên chạy lại vẫn ra kết quả giống nhau).

Chạy:  python scripts/generate_data.py
Kết quả nằm trong thư mục data/
"""
from pathlib import Path
import json

import numpy as np
import pandas as pd

SEED = 2024
rng = np.random.default_rng(SEED)
DATA = Path(__file__).resolve().parent.parent / "data"
DATA.mkdir(exist_ok=True)

# ---------------------------------------------------------------------------
# 1. Danh mục: thành phố, cửa hàng
# ---------------------------------------------------------------------------
CITIES = {
    # city: (region, weight)
    "TP. Hồ Chí Minh": ("Miền Nam", 0.30),
    "Hà Nội": ("Miền Bắc", 0.26),
    "Đà Nẵng": ("Miền Trung", 0.09),
    "Hải Phòng": ("Miền Bắc", 0.07),
    "Cần Thơ": ("Miền Nam", 0.06),
    "Bình Dương": ("Miền Nam", 0.06),
    "Đồng Nai": ("Miền Nam", 0.05),
    "Huế": ("Miền Trung", 0.04),
    "Nha Trang": ("Miền Trung", 0.04),
    "Quảng Ninh": ("Miền Bắc", 0.03),
}
city_names = list(CITIES)
city_w = np.array([v[1] for v in CITIES.values()])
city_w = city_w / city_w.sum()

stores = [
    {"store_id": "ST01", "name": "Cửa hàng Quận 1", "city": "TP. Hồ Chí Minh", "opened": "2019-03-15", "area_m2": 220},
    {"store_id": "ST02", "name": "Cửa hàng Hoàn Kiếm", "city": "Hà Nội", "opened": "2019-08-01", "area_m2": 180},
    {"store_id": "ST03", "name": "Cửa hàng Hải Châu", "city": "Đà Nẵng", "opened": "2020-11-20", "area_m2": 150},
    {"store_id": "ST04", "name": "Cửa hàng Ninh Kiều", "city": "Cần Thơ", "opened": "2022-05-10", "area_m2": 120},
]
with open(DATA / "stores.json", "w", encoding="utf-8") as f:
    json.dump({"company": "Công ty TNHH Bán lẻ Sao Mai (giả lập)", "currency": "VND", "stores": stores},
              f, ensure_ascii=False, indent=2)

# ---------------------------------------------------------------------------
# 2. Sản phẩm
# ---------------------------------------------------------------------------
catalog = {
    "Điện tử": {
        "Điện thoại": [("Điện thoại A1", 3_990_000), ("Điện thoại A5", 6_490_000), ("Điện thoại Pro X", 18_990_000)],
        "Phụ kiện": [("Tai nghe không dây", 890_000), ("Sạc nhanh 33W", 290_000), ("Ốp lưng", 120_000),
                     ("Cáp USB-C", 90_000), ("Pin dự phòng 10000mAh", 450_000)],
        "Máy tính": [("Laptop văn phòng 14\"", 12_490_000), ("Laptop gaming 15\"", 24_990_000),
                     ("Chuột không dây", 250_000), ("Bàn phím cơ", 1_290_000)],
    },
    "Gia dụng": {
        "Nhà bếp": [("Nồi cơm điện 1.8L", 1_190_000), ("Nồi chiên không dầu", 1_890_000),
                    ("Máy xay sinh tố", 790_000), ("Bộ dao 5 món", 450_000)],
        "Dọn dẹp": [("Robot hút bụi", 5_990_000), ("Máy hút bụi cầm tay", 1_590_000), ("Cây lau nhà xoay", 350_000)],
    },
    "Thời trang": {
        "Nam": [("Áo thun nam", 199_000), ("Quần jean nam", 499_000), ("Áo sơ mi nam", 359_000)],
        "Nữ": [("Đầm công sở", 559_000), ("Áo kiểu nữ", 299_000), ("Chân váy", 329_000)],
        "Giày dép": [("Giày thể thao", 890_000), ("Dép quai ngang", 159_000)],
    },
    "Sách & Văn phòng phẩm": {
        "Sách": [("Sách kỹ năng", 129_000), ("Sách lập trình Python", 239_000), ("Truyện thiếu nhi", 69_000)],
        "Văn phòng phẩm": [("Sổ tay A5", 45_000), ("Bút bi (hộp 10)", 35_000), ("Balo laptop", 390_000)],
    },
}
rows = []
pid = 1
for cat, subs in catalog.items():
    margin_lo, margin_hi = {"Điện tử": (0.08, 0.18), "Gia dụng": (0.2, 0.32),
                            "Thời trang": (0.4, 0.6), "Sách & Văn phòng phẩm": (0.25, 0.4)}[cat]
    for sub, items in subs.items():
        for name, price in items:
            margin = rng.uniform(margin_lo, margin_hi)
            cost = int(round(price * (1 - margin), -3))
            rows.append({"product_id": f"P{pid:03d}", "product_name": name, "category": cat,
                         "sub_category": sub, "unit_price": price, "unit_cost": cost})
            pid += 1
products = pd.DataFrame(rows)
products.to_csv(DATA / "products.csv", index=False)

# ---------------------------------------------------------------------------
# 3. Khách hàng
# ---------------------------------------------------------------------------
ho = ["Nguyễn", "Trần", "Lê", "Phạm", "Hoàng", "Huỳnh", "Phan", "Vũ", "Võ", "Đặng", "Bùi", "Đỗ", "Hồ", "Ngô", "Dương"]
dem_nam = ["Văn", "Minh", "Đức", "Quốc", "Hữu", "Thành", "Gia"]
dem_nu = ["Thị", "Ngọc", "Thu", "Thanh", "Khánh", "Mai", "Bảo"]
ten_nam = ["Anh", "Bình", "Cường", "Dũng", "Hải", "Hùng", "Khoa", "Long", "Nam", "Phúc", "Quân", "Sơn", "Tuấn", "Việt"]
ten_nu = ["An", "Chi", "Dung", "Giang", "Hà", "Hạnh", "Lan", "Linh", "My", "Nhung", "Phương", "Trang", "Vy", "Yến"]

N_CUST = 1200
genders = rng.choice(["Nam", "Nữ"], size=N_CUST, p=[0.46, 0.54])
names = []
for g in genders:
    if g == "Nam":
        names.append(f"{rng.choice(ho)} {rng.choice(dem_nam)} {rng.choice(ten_nam)}")
    else:
        names.append(f"{rng.choice(ho)} {rng.choice(dem_nu)} {rng.choice(ten_nu)}")
cities = rng.choice(city_names, size=N_CUST, p=city_w)
signup = pd.to_datetime("2021-01-01") + pd.to_timedelta(rng.integers(0, 365 * 4, N_CUST), unit="D")
customers = pd.DataFrame({
    "customer_id": [f"C{i:04d}" for i in range(1, N_CUST + 1)],
    "full_name": names,
    "gender": genders,
    "birth_year": rng.normal(1992, 9, N_CUST).clip(1955, 2006).astype(int),
    "city": cities,
    "region": [CITIES[c][0] for c in cities],
    "signup_date": signup.date,
    "segment": rng.choice(["Cá nhân", "Doanh nghiệp", "Thành viên VIP"], size=N_CUST, p=[0.75, 0.15, 0.10]),
})
customers.to_csv(DATA / "customers.csv", index=False)

# ---------------------------------------------------------------------------
# 4. Đơn hàng 2023-2024 (có mùa vụ: Tết, 11/11, 12/12, cuối tuần)
# ---------------------------------------------------------------------------
days = pd.date_range("2023-01-01", "2024-12-31", freq="D")
base = 6.0
trend = np.linspace(0, 3.5, len(days))
weekly = np.where(days.dayofweek >= 5, 2.5, 0)
monthly = np.where(days.month.isin([1, 2]), 2.0, 0) + np.where(days.month.isin([6, 7]), -1.0, 0)
special = np.zeros(len(days))
for md, boost in {(11, 11): 25, (12, 12): 20, (9, 9): 12, (10, 10): 10}.items():
    special += np.where((days.month == md[0]) & (days.day == md[1]), boost, 0)
# Tuần trước Tết (xấp xỉ)
for tet in ["2023-01-22", "2024-02-10"]:
    t = pd.Timestamp(tet)
    special += np.where((days >= t - pd.Timedelta(days=12)) & (days < t - pd.Timedelta(days=1)), 8, 0)
    special += np.where((days >= t) & (days <= t + pd.Timedelta(days=3)), -5, 0)
lam = np.clip(base + trend + weekly + monthly + special, 1, None)
n_per_day = rng.poisson(lam)

order_dates = np.repeat(days, n_per_day)
N = len(order_dates)
times = pd.to_timedelta(rng.integers(8 * 3600, 22 * 3600, N), unit="s")
order_ts = pd.DatetimeIndex(order_dates) + times

# Khách hàng: một số khách mua nhiều (phân phối lệch)
cust_w = rng.pareto(2.5, N_CUST) + 1
cust_w /= cust_w.sum()
order_cust = rng.choice(customers["customer_id"], size=N, p=cust_w)

# Sản phẩm: hàng rẻ bán nhiều hơn
prod_w = 1 / np.sqrt(products["unit_price"].to_numpy())
prod_w /= prod_w.sum()
order_prod = rng.choice(products["product_id"], size=N, p=prod_w)
price_map = products.set_index("product_id")["unit_price"]
prices = price_map.loc[order_prod].to_numpy()
qty = np.where(prices > 3_000_000, 1, rng.choice([1, 1, 1, 2, 2, 3, 4, 5], size=N))

disc = rng.choice([0, 0, 0, 0.05, 0.1, 0.15, 0.2], size=N)
is_sale_day = ((order_ts.month == order_ts.day) & order_ts.month.isin([9, 10, 11, 12]))
disc = np.where(is_sale_day, rng.choice([0.1, 0.2, 0.3], size=N), disc)

channel = rng.choice(["Website", "App", "Cửa hàng", "Sàn TMĐT"], size=N, p=[0.25, 0.30, 0.20, 0.25])
payment = rng.choice(["COD", "Thẻ", "Ví điện tử", "Chuyển khoản"], size=N, p=[0.30, 0.20, 0.32, 0.18])
status = rng.choice(["Hoàn thành", "Đã hủy", "Đổi trả"], size=N, p=[0.90, 0.07, 0.03])
ship = np.where(channel == "Cửa hàng", 0, rng.choice([0, 15_000, 25_000, 35_000], size=N))

orders = pd.DataFrame({
    "order_id": [f"DH{i:06d}" for i in range(1, N + 1)],
    "order_date": order_ts.strftime("%Y-%m-%d %H:%M:%S"),
    "customer_id": order_cust,
    "product_id": order_prod,
    "quantity": qty,
    "unit_price": prices,
    "discount": disc,
    "shipping_fee": ship,
    "channel": channel,
    "payment_method": payment,
    "status": status,
    "rating": np.where(status == "Hoàn thành",
                       rng.choice([1, 2, 3, 4, 5, np.nan], size=N, p=[0.03, 0.04, 0.12, 0.33, 0.33, 0.15]),
                       np.nan),
})
orders.to_csv(DATA / "orders.csv", index=False)

# ---------------------------------------------------------------------------
# 5. sales_dirty.csv — dữ liệu "bẩn" để luyện làm sạch
# ---------------------------------------------------------------------------
dirty = orders.sample(800, random_state=SEED).merge(customers[["customer_id", "city"]], on="customer_id")
dirty = dirty.merge(products[["product_id", "product_name", "category"]], on="product_id")
dirty = dirty[["order_id", "order_date", "customer_id", "city", "product_name", "category",
               "quantity", "unit_price", "discount", "channel", "status"]].copy()
dirty = dirty.astype(object)

city_variants = {
    "TP. Hồ Chí Minh": ["TP. Hồ Chí Minh", "TP.HCM", "Ho Chi Minh", "HCM", "tp. hồ chí minh ", "Sài Gòn"],
    "Hà Nội": ["Hà Nội", "Ha Noi", "HN", " hà nội", "Hà Nội "],
    "Đà Nẵng": ["Đà Nẵng", "Da Nang", "đà nẵng"],
}
for i in dirty.index:
    c = dirty.at[i, "city"]
    if c in city_variants and rng.random() < 0.45:
        dirty.at[i, "city"] = rng.choice(city_variants[c])

# Ngày tháng nhiều định dạng
for i in dirty.index:
    ts = pd.Timestamp(dirty.at[i, "order_date"])
    r = rng.random()
    if r < 0.6:
        dirty.at[i, "order_date"] = ts.strftime("%Y-%m-%d")
    elif r < 0.85:
        dirty.at[i, "order_date"] = ts.strftime("%d/%m/%Y")
    else:
        dirty.at[i, "order_date"] = ts.strftime("%d-%m-%Y")

# Giá dạng chuỗi "1.190.000đ" hoặc "1,190,000 VND"
for i in dirty.index:
    p = int(dirty.at[i, "unit_price"])
    r = rng.random()
    if r < 0.3:
        dirty.at[i, "unit_price"] = f"{p:,}".replace(",", ".") + "đ"
    elif r < 0.45:
        dirty.at[i, "unit_price"] = f"{p:,} VND"

# Giảm giá dạng "10%"
for i in dirty.index:
    if rng.random() < 0.3:
        dirty.at[i, "discount"] = f"{int(float(dirty.at[i, 'discount']) * 100)}%"

# Giá trị thiếu
for k, (col, frac) in enumerate({"city": 0.04, "quantity": 0.03, "channel": 0.05, "category": 0.02}.items()):
    idx = dirty.sample(frac=frac, random_state=100 + k).index
    dirty.loc[idx, col] = np.nan

# Ngoại lệ & lỗi nhập liệu
out_idx = dirty.sample(6, random_state=7).index
dirty.loc[out_idx[:3], "quantity"] = [120, 250, -2]
dirty.loc[out_idx[3:], "status"] = ["hoàn thành", "HOAN THANH", "Da huy"]

# Khoảng trắng thừa trong tên sản phẩm
ws_idx = dirty.sample(40, random_state=11).index
dirty.loc[ws_idx, "product_name"] = "  " + dirty.loc[ws_idx, "product_name"].astype(str) + " "

# Dòng trùng lặp
dups = dirty.sample(25, random_state=3)
dirty = pd.concat([dirty, dups]).sample(frac=1, random_state=5).reset_index(drop=True)
dirty.to_csv(DATA / "sales_dirty.csv", index=False)

# ---------------------------------------------------------------------------
# 6. web_traffic_daily.csv — chuỗi thời gian
# ---------------------------------------------------------------------------
d = pd.date_range("2023-01-01", "2024-12-31", freq="D")
t = np.arange(len(d))
sessions = (3000 + t * 2.2 + 600 * np.sin(2 * np.pi * t / 365.25 + 1)
            - 500 * (d.dayofweek >= 5) + rng.normal(0, 180, len(d)))
sessions[(d.month == 11) & (d.day == 11)] *= 2.8
sessions[(d.month == 12) & (d.day == 12)] *= 2.3
sessions = sessions.round().astype(int)
users = (sessions * rng.uniform(0.68, 0.78, len(d))).round().astype(int)
pageviews = (sessions * rng.uniform(2.6, 3.6, len(d))).round().astype(int)
bounce = rng.normal(0.42, 0.04, len(d)).clip(0.25, 0.65).round(3)
conv = rng.binomial(sessions, 0.021)
traffic = pd.DataFrame({"date": d.date, "sessions": sessions, "users": users, "pageviews": pageviews,
                        "bounce_rate": bounce, "conversions": conv})
# vài ngày mất dữ liệu (tracking lỗi)
traffic = traffic.drop(traffic.sample(9, random_state=1).index)
traffic.to_csv(DATA / "web_traffic_daily.csv", index=False)

# ---------------------------------------------------------------------------
# 7. employees.xlsx — nhiều sheet
# ---------------------------------------------------------------------------
depts = pd.DataFrame({
    "dept_id": ["D01", "D02", "D03", "D04", "D05"],
    "dept_name": ["Kinh doanh", "Marketing", "Kỹ thuật", "Nhân sự", "Tài chính"],
    "manager": ["Trần Minh Quân", "Lê Thu Trang", "Phạm Đức Long", "Nguyễn Thị Lan", "Vũ Gia Huy"],
})
N_EMP = 150
dept_ids = rng.choice(depts["dept_id"], N_EMP, p=[0.35, 0.15, 0.30, 0.08, 0.12])
level = rng.choice(["Junior", "Middle", "Senior", "Lead"], N_EMP, p=[0.35, 0.35, 0.22, 0.08])
base_sal = {"Junior": 11, "Middle": 18, "Senior": 28, "Lead": 40}
dept_mult = {"D01": 1.0, "D02": 0.95, "D03": 1.2, "D04": 0.9, "D05": 1.05}
salary = [round(base_sal[l] * dept_mult[dd] * rng.uniform(0.85, 1.2), 1) for l, dd in zip(level, dept_ids)]
emp_genders = rng.choice(["Nam", "Nữ"], N_EMP)
emp_names = [f"{rng.choice(ho)} {rng.choice(dem_nam if g == 'Nam' else dem_nu)} "
             f"{rng.choice(ten_nam if g == 'Nam' else ten_nu)}" for g in emp_genders]
employees = pd.DataFrame({
    "emp_id": [f"NV{i:03d}" for i in range(1, N_EMP + 1)],
    "full_name": emp_names,
    "gender": emp_genders,
    "dept_id": dept_ids,
    "level": level,
    "hire_date": (pd.to_datetime("2016-01-01")
                  + pd.to_timedelta(rng.integers(0, 365 * 9, N_EMP), unit="D")).date,
    "salary_million_vnd": salary,
    "performance_score": rng.normal(3.6, 0.6, N_EMP).clip(1, 5).round(1),
    "remote_days_per_week": rng.choice([0, 1, 2, 3], N_EMP, p=[0.3, 0.3, 0.3, 0.1]),
})
with pd.ExcelWriter(DATA / "employees.xlsx") as xw:
    employees.to_excel(xw, sheet_name="employees", index=False)
    depts.to_excel(xw, sheet_name="departments", index=False)

# ---------------------------------------------------------------------------
# 8. student_scores.csv — nhỏ, dùng cho các bài Python cơ bản
# ---------------------------------------------------------------------------
N_ST = 40
st_g = rng.choice(["Nam", "Nữ"], N_ST)
students = pd.DataFrame({
    "student_id": [f"SV{i:02d}" for i in range(1, N_ST + 1)],
    "name": [f"{rng.choice(ho)} {rng.choice(ten_nam if g == 'Nam' else ten_nu)}" for g in st_g],
    "class": rng.choice(["DA01", "DA02"], N_ST),
    "python": rng.normal(7.2, 1.4, N_ST).clip(0, 10).round(1),
    "statistics": rng.normal(6.8, 1.6, N_ST).clip(0, 10).round(1),
    "sql": rng.normal(7.5, 1.2, N_ST).clip(0, 10).round(1),
})
students.to_csv(DATA / "student_scores.csv", index=False)

print("Đã tạo dữ liệu trong", DATA)
for p in sorted(DATA.iterdir()):
    print(f"  {p.name:28s} {p.stat().st_size / 1024:8.1f} KB")
print(f"  orders: {len(orders):,} dòng | customers: {len(customers):,} | products: {len(products)}")
