# Căn cứ nghiệp vụ CaseCo

Thông tin tham chiếu từ hợp đồng/catalog Ngày 3 commit 86984f095cb6464756164179c5d21f82a90098c4 và schema/handout Ngày 4 commit d2f996d78452e5b0a562befed6386c5ed957a0d9. Đây là bản nháp áp dụng Day 04, chưa có phê duyệt mới.

- `chuyen_di`: khóa chuyen_id; kênh ung_dung/doi_tac/doanh_nghiep; trạng thái hoan_thanh/huy. Giá cước tính bằng VND, số nguyên không âm. Phạm vi yêu cầu giá/thời điểm kết thúc là chuyến hoàn thành.
- `thanh_toan`: khóa thanh_toan_id; tham chiếu chuyen_id; tiền so_tien, đơn vị don_vi; trạng thái thanh_cong/that_bai; thời gian thoi_diem. Không giả định có thanh_toan_luc hoặc hoan_tien_luc nếu CSV không có.
- Mã tài xế chuẩn trong dữ liệu minh họa có dạng TX và bốn chữ số; mã ngoài mẫu cần đối chiếu master. Không suy ra hai mã là cùng người chỉ từ hậu tố.
- Chuyến hủy trước khi tài xế nhận có thể thiếu tai_xe_id. Không áp bắt buộc tài xế/giá/kết thúc cho mọi chuyến hủy.
- Có ngoại lệ khuyến mãi miễn phí: nếu giá 0 có mã FREE100 thì không tự coi là lỗi. Các khuyến mãi khác cũng cần kiểm tra hợp đồng trước đối chiếu giá/tiền. Không mặc định mọi 0 hợp lệ hoặc mọi 0 sai.
- Nếu input là dữ liệu tuần 48 của bài này, mốc trích được tài liệu bộ dữ liệu khai báo là 2026-11-30 06:00 UTC+7. Với tuần khác phải lấy mốc của tuần đó, không cố định mốc này trong quy tắc chung.
- Giá thấp không có biểu giá đối chiếu chỉ là nghi vấn. Hạn ghi nhận 24 giờ là đề xuất, không phải SLA đã duyệt.
- Owner bảng chuyến đi trong catalog là Trưởng khối Vận hành; thanh toán là Trưởng khối Tài chính. Không coi quyền dùng công cụ là phê duyệt sửa dữ liệu.
