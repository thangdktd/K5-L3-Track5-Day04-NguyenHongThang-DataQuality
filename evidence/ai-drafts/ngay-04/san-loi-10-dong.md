# Phiếu 10 dòng, bản hỗ trợ AI

Nguồn: Codex đọc CSV và đối chiếu hợp đồng. Học viên chưa viết/duyệt hoặc chấm chéo. Số dòng không tính header. Bảng này không được khai là hoạt động lớp đã hoàn thành.

| Dòng | Chuyến | Lỗi hay nghi vấn | Chiều | Bằng chứng | Phe thấy đau nhất |
|---|---|---|---|---|---|
| 1 | CX1001 | Sạch | Không thấy vi phạm theo scope đã kiểm | Thời gian đặt/kết thúc/ghi nhận có thứ tự; giá 64000, kênh và mã theo miền | Không xác định ảnh hưởng lỗi |
| 2 | CX1002 | Lỗi | Đầy đủ | hoan_thanh nhưng gia_cuoc_vnd trống, trái yêu cầu giá khi hoàn thành | Tài chính |
| 3 | CX1003 | Lỗi | Hợp lệ | kenh là Doi tac, khác miền chuẩn doi_tac | Marketing |
| 4 | CX1004 | Lỗi | Nhất quán | Đặt 08:20 nhưng kết thúc 08:05 cùng ngày | Data Science |
| 5 | CX1005 | Nghi vấn | Kịp thời | Ghi nhận sau kết thúc 73 giờ 14 phút; vượt ngưỡng đề xuất 24 giờ, chưa có SLA được duyệt | Tài chính |
| 6 | CX1005 | Lỗi | Duy nhất | Trùng khóa dòng 5, hai dòng khác thời gian ghi nhận; một dòng dư, chưa biết bản chuẩn | Tài chính |
| 7 | CX1007 | Nghi vấn | Chính xác | Giá 47 VND, thấp so với ngưỡng sàng lọc đề xuất 5000 VND; thiếu biểu giá để kết luận sai | Tài chính |
| 8 | CX1008 | Nghi vấn | Duy nhất | TX0023-B ngoài mẫu chuẩn; golden record Ngày 3 có cơ chế mã alias, nhưng thiếu master Day 04 để kết luận cùng người | Data Science |
| 9 | CX1009 | Lỗi | Nhất quán | Kết thúc 22/12 nhưng ghi nhận hoàn thành 22/11. Vi phạm thứ tự sự kiện ngay cả khi chưa biết mốc trích của file 10 dòng | Data Science |
| 10 | CX1010 | Lỗi | Hợp lệ | gia_cuoc_vnd = -45000 trái miền không âm | Tài chính |

**Cặp chấm chéo là:** Chưa có hoạt động chấm chéo.

**Một dòng hai cặp ghi khác nhau, và nhóm chốt thế nào:** Chưa thực hiện. Các nghi vấn trên cần học viên/Owner xác nhận. Không đổi thành lỗi chắc chắn chỉ để khớp bài chấm.
