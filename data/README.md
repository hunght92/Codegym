# Bộ dữ liệu mẫu

Đây là dữ liệu **giả lập** của "Công ty TNHH Bán lẻ Sao Mai", một chuỗi bán lẻ đa kênh không có thật, trong giai đoạn 2023–2024. Toàn bộ dữ liệu sinh ra từ `scripts/generate_data.py` với seed cố định, nên bạn có thể tạo lại bất cứ lúc nào. Mọi tên người đều là ngẫu nhiên.

## orders.csv (~6.600 dòng), mỗi dòng là một đơn hàng
| Cột | Mô tả |
|---|---|
| order_id | Mã đơn (`DH000001`) |
| order_date | Thời điểm đặt hàng |
| customer_id | → customers.csv |
| product_id | → products.csv |
| quantity | Số lượng |
| unit_price | Đơn giá (VND) |
| discount | Tỷ lệ giảm giá, từ 0 đến 0,3 |
| shipping_fee | Phí giao hàng (VND) |
| channel | Website / App / Cửa hàng / Sàn TMĐT |
| payment_method | COD / Thẻ / Ví điện tử / Chuyển khoản |
| status | Hoàn thành / Đã hủy / Đổi trả |
| rating | Điểm đánh giá 1–5 (có thể để trống) |

Doanh thu được tính bằng `quantity * unit_price * (1 - discount)`. Dữ liệu có mùa vụ: tăng trước Tết, tăng mạnh vào các ngày đôi 9/9, 10/10, 11/11, 12/12, cao hơn vào cuối tuần, và có xu hướng tăng trưởng qua thời gian.

## products.csv (33 dòng)
`product_id, product_name, category, sub_category, unit_price, unit_cost`. Gồm 4 danh mục: Điện tử, Gia dụng, Thời trang, Sách & Văn phòng phẩm. Biên lợi nhuận khác nhau giữa các danh mục.

## customers.csv (1.200 dòng)
`customer_id, full_name, gender, birth_year, city, region, signup_date, segment`

## sales_dirty.csv (825 dòng), dùng cho Bài 07
Đây là một mẫu đơn hàng đã được "làm bẩn" có chủ đích:
- Tên thành phố viết nhiều kiểu (`HCM`, `TP.HCM`, `Sài Gòn`, ` hà nội`…)
- Ngày tháng ở 3 định dạng (`2024-07-12`, `12/07/2024`, `12-07-2024`)
- Giá dạng chuỗi (`1.190.000đ`, `1,190,000 VND`); giảm giá dạng `10%`
- Giá trị thiếu ở các cột city, quantity, channel, category
- 25 dòng trùng lặp, số lượng âm hoặc lớn bất thường, trạng thái viết sai

## web_traffic_daily.csv (722 dòng), dùng cho Bài 10
`date, sessions, users, pageviews, bounce_rate, conversions`. **Thiếu 9 ngày** do lỗi tracking.

## employees.xlsx, dùng cho Bài 06 và 11
- Sheet `employees` (150 dòng): `emp_id, full_name, gender, dept_id, level, hire_date, salary_million_vnd, performance_score, remote_days_per_week`
- Sheet `departments`: `dept_id, dept_name, manager`

## student_scores.csv (40 dòng), dùng cho Bài 04
`student_id, name, class, python, statistics, sql`

## stores.json, dùng cho Bài 04 và 06
JSON lồng nhau chứa thông tin 4 cửa hàng.
