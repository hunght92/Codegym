# Lộ trình chi tiết 10 tuần

Thời lượng gợi ý là **6–8 giờ mỗi tuần**: khoảng 40% đọc và chạy ví dụ, 60% làm bài tập. Đừng chỉ đọc. Hãy gõ lại code, sửa thử và xem kết quả thay đổi ra sao.

## Giai đoạn 1: Nền tảng Python (Tuần 1–3)

| Tuần | Bài | Sau tuần này bạn có thể… |
|---|---|---|
| 1 | 00, 01 | Mở Codespace, chạy notebook; tính toán và định dạng số tiền; làm sạch một chuỗi |
| 2 | 02, 03 | Lưu dữ liệu bằng list/dict; viết hàm có xử lý lỗi; dùng comprehension |
| 3 | 04, 05 | Đọc CSV/JSON bằng Python thuần; tính toán trên mảng NumPy, lọc bằng điều kiện |

**Tự kiểm tra:** viết được hàm `parse_price("1.190.000đ") -> 1190000` mà không cần tra cứu.

## Giai đoạn 2: pandas, công cụ chính (Tuần 4–6) ⭐

| Tuần | Bài | Sau tuần này bạn có thể… |
|---|---|---|
| 4 | 06 | Đọc CSV/Excel/JSON; khám phá dữ liệu bằng 6 lệnh; lọc, sắp xếp, tạo cột mới |
| 5 | 07 | Làm sạch một bộ dữ liệu bẩn theo checklist, rồi gói lại thành hàm |
| 5–6 | 08 | Ghép 3 bảng; trả lời câu hỏi kinh doanh bằng groupby/pivot |

**Tự kiểm tra:** chuyển được câu SQL `SELECT city, SUM(revenue) FROM ... WHERE status='Hoàn thành' GROUP BY city ORDER BY 2 DESC` sang pandas.

## Giai đoạn 3: Phân tích & trình bày (Tuần 6–9)

| Tuần | Bài | Sau tuần này bạn có thể… |
|---|---|---|
| 6–7 | 09 | Chọn đúng loại biểu đồ; vẽ biểu đồ có tiêu đề nêu thông điệp |
| 7 | 10 | Gộp dữ liệu theo tuần/tháng; tính trung bình trượt, so sánh cùng kỳ |
| 8 | 11 | Mô tả phân phối; kiểm định khác biệt giữa 2 nhóm và diễn giải p-value |
| 9 | 12 | Dựng bảng cohort retention; phân khúc khách hàng bằng RFM |

## Giai đoạn 4: Dự án (Tuần 10) 🏆
Làm `notebooks/13_du_an_cuoi_khoa.ipynb` theo đề bài trong `projects/DE_BAI_DU_AN.md`. Đưa dự án lên GitHub để dùng làm **portfolio**.

---

## ✅ Checklist kỹ năng Data Analyst với Python

- [ ] Đọc dữ liệu từ CSV, Excel (nhiều sheet), JSON
- [ ] `info()`, `describe()`, `value_counts()`, `isna().sum()` với mọi bộ dữ liệu mới
- [ ] Lọc bằng nhiều điều kiện, `query`, `isin`, `between`
- [ ] Chuẩn hóa chuỗi bằng `.str`, ánh xạ bằng `map(dict)`
- [ ] Chuyển kiểu an toàn: `to_numeric`/`to_datetime` với `errors="coerce"`
- [ ] Xử lý trùng lặp, giá trị thiếu, outlier, và giải thích được lý do chọn cách xử lý
- [ ] `merge` đúng loại join, dùng `validate` để tránh nhân bản dữ liệu
- [ ] `groupby().agg()` với nhiều chỉ số; `pivot_table`; `transform`
- [ ] `resample`, `rolling`, `pct_change`, so sánh cùng kỳ
- [ ] Vẽ line/bar/hist/box/scatter/heatmap, có tiêu đề nêu insight
- [ ] Mean so với median; tương quan khác nhân quả; đọc p-value
- [ ] Cohort retention, RFM, Pareto
- [ ] Viết kết luận theo cấu trúc **Phát hiện → Đề xuất → Chỉ số theo dõi**

---

## 📖 Học tiếp sau khóa này

| Hướng | Gợi ý |
|---|---|
| SQL | Phân tích dữ liệu thực tế đều cần SQL; thử `duckdb` để chạy SQL trực tiếp trên DataFrame |
| BI | Power BI / Looker Studio / Tableau để làm dashboard |
| Dashboard bằng Python | Streamlit, Plotly |
| Dữ liệu lớn | Polars, DuckDB |
| Machine Learning | scikit-learn: hồi quy, phân loại, phân cụm khách hàng |
| Tài liệu tham khảo | *Python for Data Analysis* (Wes McKinney, tác giả của pandas; bản online miễn phí), tài liệu chính thức của pandas: *User Guide* |

**Dữ liệu thật để luyện tập:** Kaggle Datasets, Tổng cục Thống kê (gso.gov.vn), data.gov.vn, Google Dataset Search.
