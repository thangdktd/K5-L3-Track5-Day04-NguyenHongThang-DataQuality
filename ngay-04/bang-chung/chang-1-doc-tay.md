# Chặng 1 · Đọc thủ công bằng Codex

**Câu lệnh dùng để đối chiếu:** Kiểm tra chất lượng dữ liệu tuần này giúp tôi

Dò trực tiếp văn bản của hai CSV tuần 48 lúc 06:00 ngày 30/11/2026, trước khi tích hợp và chạy `profile.py` trên tuần 48. Ghi một ví dụ cho mỗi điều kiện quan sát được. Các cặp thanh toán và chuyến được đối chiếu bằng mã. Đây là lượt thủ công trong phiên làm bài, số loại dưới đây là số quan sát được trong lượt này.

| Tệp | Chiều | Cột và loại lỗi | Bằng chứng đọc được |
|---|---|---|---|
| Chuyến đi | Hợp lệ | Trạng thái ngoài miền | `CX48002`: `hoan thanh`. |
| Chuyến đi | Duy nhất | Mã tài xế không chuẩn | `CX48012`: `TX0041-B`. |
| Chuyến đi | Nhất quán | Kết thúc trước đặt | `CX48039`: 20:47 trước 20:59 cùng ngày. |
| Chuyến đi | Đầy đủ | Chuyến hoàn thành thiếu giá | `CX48078`: giá trống. |
| Chuyến đi | Đầy đủ | Chuyến hoàn thành thiếu tài xế | `CX48098`: mã tài xế trống. |
| Chuyến đi | Hợp lệ | Giá âm | `CX48104`: −103.000 VND. |
| Chuyến đi | Kịp thời | Ghi nhận trễ hơn 2 giờ | `CX48106`: kết thúc 25/11 18:43, ghi nhận 27/11 08:43. |
| Chuyến đi | Hợp lệ | Kênh ngoài miền | `CX48136`: `Doi tac`. |
| Chuyến đi | Duy nhất | Mã chuyến trùng | `CX48142` xuất hiện lại ngay sau `CX48181`. |
| Chuyến đi | Hợp lệ | Kết thúc sau mốc trích | `CX48322`: kết thúc 29/12, mốc trích 30/11. |
| Thanh toán | Hợp lệ | Đơn vị khác VND | `TT480010`: 160 `nghin_VND`. |
| Thanh toán | Nhất quán | Thanh toán lệch cước trên 1.000 VND | `TT480034` của `CX48038`: 103.000 so với 84.000 VND. |

- **Nghi vấn:** `CX48150` ghi giá 105 VND, cần đối chiếu nguồn tính cước.
- **Hợp lệ:** `CX48023` giá 0 có mã `FREE100`. Chuyến hủy `CX48004` thiếu giá và giờ kết thúc theo trạng thái.
- **Kết quả:** 12 loại lỗi có ví dụ, 1 loại nghi vấn, 0 báo động giả trong lượt này.
