# 🐍 Python cho Phân tích Dữ liệu: học từ con số 0

Khóa tự học bằng tiếng Việt, gồm **14 bài**, mất khoảng **10 tuần** (6–8 giờ/tuần). Bạn chỉ cần trình duyệt: toàn bộ môi trường chạy trên **GitHub Codespaces**, không phải cài đặt gì.

Học xong, bạn sẽ tự làm được trọn quy trình của một Data Analyst: **đọc dữ liệu → làm sạch → biến đổi → phân tích → trực quan hóa → kết luận & đề xuất**, trên bộ dữ liệu bán lẻ mô phỏng sát thực tế Việt Nam.

---

## 🚀 Bắt đầu trong 3 phút

1. Nhấn **Fork** (góc trên bên phải) để có bản repo của riêng bạn
2. Trong repo vừa fork, chọn **Code → Codespaces → Create codespace on main**
3. Chờ 2–4 phút để môi trường được dựng và thư viện được cài tự động (chỉ lần đầu)
4. Mở `notebooks/00_bat_dau.ipynb`, chọn kernel **Python 3 (Data Analysis)** hoặc **Python 3.12**, rồi bắt đầu học

> 💡 **Tiết kiệm giờ miễn phí:** tài khoản GitHub cá nhân được một lượng giờ Codespaces miễn phí mỗi tháng. Khi học xong, vào https://github.com/codespaces và **Stop** codespace. Máy 2 nhân là đủ cho khóa học này.

### Lưu bài làm
Codespace là một máy riêng của bạn. Muốn lưu bài lên GitHub, mở Terminal (`Ctrl + ~`) và chạy:
```bash
git add notebooks/
git commit -m "Hoàn thành bài 06"
git push
```

### Chạy trên máy cá nhân (không bắt buộc)
```bash
python -m venv .venv && source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
jupyter lab
```

---

## 📚 Chương trình học

| Tuần | Bài | Nội dung chính | Dữ liệu |
|---|---|---|---|
| 1 | **00** Bắt đầu | Codespaces, Jupyter, phím tắt, Markdown | — |
| 1 | **01** Python cơ bản | Biến, kiểu dữ liệu, toán tử, f-string, xử lý chuỗi | — |
| 2 | **02** Cấu trúc dữ liệu | list, tuple, dict, set, comprehension, list of dicts | — |
| 2 | **03** Điều khiển & hàm | if/for/while, hàm, lambda, try/except | — |
| 3 | **04** File & module | pathlib, csv, json, datetime, Counter | student_scores, stores, orders |
| 3 | **05** NumPy | ndarray, vector hóa, broadcasting, boolean mask, axis | mô phỏng |
| 4 | **06** pandas cơ bản ⭐ | Series/DataFrame, đọc dữ liệu, loc/iloc, lọc, query | orders, employees |
| 5 | **07** Làm sạch dữ liệu ⭐ | Chuẩn hóa chuỗi, kiểu, ngày tháng, trùng lặp, outlier, thiếu | sales_dirty |
| 5–6 | **08** Biến đổi & tổng hợp ⭐ | merge, groupby/agg, pivot_table, melt, cut/qcut, transform | orders + products + customers |
| 6–7 | **09** Trực quan hóa | matplotlib, seaborn, chọn biểu đồ, kể chuyện bằng dữ liệu | sales |
| 7 | **10** Chuỗi thời gian | resample, rolling, shift, YoY, mùa vụ, phát hiện bất thường | web_traffic_daily |
| 8 | **11** Thống kê & EDA | Mô tả, tương quan, khoảng tin cậy, t-test, chi-square | employees, sales |
| 9 | **12** Phân tích khách hàng | Pareto, Cohort retention, phân khúc RFM, CLV | sales |
| 10 | **13** Dự án cuối khóa 🏆 | Báo cáo kinh doanh năm & đề xuất chiến lược | toàn bộ |

Mỗi bài gồm **lý thuyết ngắn, ví dụ chạy được và 3–6 bài tập**. Lời giải nằm trong `solutions/` (đã có sẵn kết quả chạy). Chi tiết mục tiêu từng tuần và cách tự đánh giá có trong [docs/LO_TRINH.md](docs/LO_TRINH.md).

---

## 🗂️ Cấu trúc repo

```
├── .devcontainer/devcontainer.json   # cấu hình Codespaces (Python 3.12 + extension Jupyter)
├── requirements.txt                  # thư viện: numpy, pandas, matplotlib, seaborn, scipy, openpyxl
├── data/                             # dữ liệu mẫu (xem data/README.md)
├── notebooks/                        # 👉 BÀI HỌC: làm bài trực tiếp ở đây
├── solutions/                        # lời giải, chỉ xem sau khi đã tự làm
├── projects/DE_BAI_DU_AN.md          # đề bài dự án cuối khóa + gợi ý dự án mở rộng
├── docs/LO_TRINH.md                  # lộ trình chi tiết, checklist kỹ năng, tài liệu thêm
├── scripts/
│   ├── generate_data.py              # sinh lại bộ dữ liệu (seed cố định)
│   └── helpers.py                    # format_vnd(), load_sales()
└── output/                           # file kết quả bạn xuất ra (được git bỏ qua)
```

---

## 🎯 Cơ sở thiết kế chương trình

Thứ tự và nội dung bài học được tổng hợp từ cấu trúc chung của những khóa Python cho phân tích dữ liệu được đánh giá cao, rồi điều chỉnh cho người mới bắt đầu ở Việt Nam:

- **Coursera:** *Python for Everybody* (University of Michigan): nền tảng Python thuần trước khi dùng thư viện. *IBM Data Analyst*, gồm *Python for Data Science, AI & Development* và *Data Analysis with Python*: quy trình làm sạch, tổng hợp, thống kê.
- **Udemy:** các bootcamp *Python for Data Science and Machine Learning* và *Data Analysis with Pandas and Python*: học NumPy trước pandas, tập trung sâu vào pandas, trực quan hóa bằng matplotlib/seaborn.
- **LinkedIn Learning:** *Python for Data Science Essential Training* và *Python for Data Analysis* paths: học theo dự án, EDA, kể chuyện bằng dữ liệu.

Những điểm chung được giữ lại: Python thuần → NumPy → **pandas (phần nặng nhất)** → làm sạch → trực quan hóa → thống kê → dự án thực tế. Phần bổ sung so với các khóa trên:
- Toàn bộ dữ liệu theo **bối cảnh Việt Nam**: tiền VND, tỉnh thành, mùa Tết, ngày sale 11/11.
- Một bộ dữ liệu "bẩn" được thiết kế riêng để luyện làm sạch, vì đây là việc chiếm nhiều thời gian nhất khi đi làm thật.
- Thêm **Cohort & RFM**, hai kỹ thuật được nhà tuyển dụng ngành bán lẻ và TMĐT hỏi nhiều.
- Có bảng đối chiếu **SQL ↔ pandas**, hữu ích cho người đã biết SQL.

---

## ❓ Câu hỏi thường gặp

**Không thấy kernel?** Mở Command Palette (`Ctrl+Shift+P`) → *Python: Select Interpreter* → `/usr/local/bin/python`. Nếu vẫn lỗi, chạy `pip install -r requirements.txt` trong Terminal.

**Lỗi `FileNotFoundError: ../data/...`?** Notebook phải được chạy từ thư mục `notebooks/` hoặc `solutions/`. Đừng di chuyển notebook sang thư mục khác.

**Lỡ làm hỏng dữ liệu?** Chạy `python scripts/generate_data.py` để sinh lại y hệt ban đầu.

**Muốn làm lại bài từ đầu?** Chạy `git checkout -- notebooks/06_pandas_co_ban.ipynb`.
