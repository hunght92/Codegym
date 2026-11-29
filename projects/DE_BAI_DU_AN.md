# 🏆 Dự án cuối khóa: Báo cáo kinh doanh 2024, chuỗi bán lẻ Sao Mai

## Bối cảnh
Bạn vừa vào làm Data Analyst tại Sao Mai, chuỗi bán lẻ đa kênh gồm Website, App, Cửa hàng và Sàn TMĐT, bán đồ điện tử, gia dụng, thời trang và sách. Giám đốc điều hành muốn có một báo cáo trước buổi họp kế hoạch năm 2025.

> "Tôi cần biết năm 2024 chúng ta làm tốt ở đâu, chưa tốt ở đâu, và nên dồn nguồn lực vào 3 việc gì trong năm 2025."

## Dữ liệu
Toàn bộ dữ liệu nằm trong thư mục `data/`: `orders.csv`, `products.csv`, `customers.csv`, `web_traffic_daily.csv`. Bạn có thể dùng `scripts/helpers.load_sales()` để có sẵn bảng đã ghép.

## Câu hỏi bắt buộc
| # | Câu hỏi |
|---|---|
| A | KPI 2024 so với 2023: doanh thu, lợi nhuận gộp, biên LN, số đơn, AOV, số khách, tỷ lệ hủy |
| B | Xu hướng và mùa vụ: tháng nào mạnh/yếu? Các ngày sale đóng góp bao nhiêu? |
| C | Sản phẩm: nhóm nào tạo doanh thu, nhóm nào tạo lợi nhuận? Có nhóm nào "bán nhiều mà lãi ít"? |
| D | Kênh và khu vực: kênh nào hiệu quả nhất (doanh thu, AOV, tỷ lệ hủy, rating)? Vùng nào tăng trưởng nhanh nhất? |
| E | Khách hàng: tỷ lệ khách mới so với khách quay lại, phân khúc RFM, retention |

## Câu hỏi mở rộng (chọn ít nhất 1)
- Traffic website có liên quan đến số đơn không? Conversion rate thay đổi thế nào?
- Khung giờ và ngày trong tuần nào nên chạy quảng cáo?
- Giảm giá sâu có thật sự giúp tăng số lượng bán hay chỉ làm giảm lợi nhuận?
- Nếu tăng retention tháng thứ 1 thêm 5 điểm %, doanh thu năm có thể tăng bao nhiêu? (ước tính đơn giản)

## Sản phẩm cần nộp
1. Notebook `notebooks/13_du_an_cuoi_khoa.ipynb` chạy được từ đầu đến cuối (Restart & Run All)
2. Mỗi câu hỏi có **ít nhất 1 bảng hoặc biểu đồ** kèm **1–2 câu insight**
3. Phần **Tóm tắt cho lãnh đạo** ở đầu notebook (5 gạch đầu dòng)
4. **3 đề xuất**, mỗi đề xuất có cấu trúc: *Phát hiện (kèm số liệu) → Hành động → Chỉ số đo lường thành công*

## Thang điểm (100)
| Tiêu chí | Điểm |
|---|---|
| Kiểm tra và xử lý dữ liệu đúng | 20 |
| Phân tích trả lời đúng câu hỏi | 30 |
| Biểu đồ rõ ràng, tiêu đề nêu thông điệp, có đơn vị | 20 |
| Insight và đề xuất có cơ sở, khả thi | 20 |
| Code gọn, có chú thích, chạy lại được | 10 |

## Gợi ý trình bày
- Đặt câu trả lời ở đầu (**answer first**), chi tiết ở phía sau
- Dùng đơn vị dễ đọc như "1,25 tỷ" thay vì "1250000000"
- Mỗi biểu đồ chỉ truyền tải một thông điệp
- Tách rõ **sự thật** (số liệu) với **giả định** (diễn giải của bạn)

---

## 💼 Gợi ý dự án portfolio tiếp theo (dữ liệu thật)
1. **Giá nhà/căn hộ**: thu thập dữ liệu công khai, phân tích giá theo quận và diện tích
2. **Chất lượng không khí**: dữ liệu AQI Hà Nội/TP.HCM, phân tích theo mùa và giờ trong ngày
3. **Thị trường chứng khoán**: giá lịch sử của cổ phiếu VN30, tính lợi suất, độ biến động, tương quan
4. **Bộ dữ liệu Kaggle**: *Brazilian E-Commerce (Olist)*, *Online Retail II (UCI)*, rồi áp dụng lại Cohort và RFM
