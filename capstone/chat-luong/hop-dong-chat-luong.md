# Hợp đồng chất lượng dữ liệu · Cá nhân · @congcoderht

Bản nháp để hai bên duyệt. Kiểm vi phạm trên dữ liệu nguồn mỗi lô trước phát hành.

**Bên cung cấp:** Ứng dụng đặt xe và hệ thống thanh toán CaseCo, gồm dữ liệu giao dịch do đối tác chuyển tới.

**Bên sử dụng:** Trưởng Data Engineering vận hành nạp, Marketing và Giám đốc Kinh doanh dùng báo cáo, nhóm Khoa học dữ liệu vận hành mô hình tài xế.

**Owner hợp đồng (chức danh):** Chủ tịch hội đồng dữ liệu điều phối hợp đồng liên miền (đề xuất). Trưởng khối Vận hành duyệt phần chuyến đi, Trưởng khối Tài chính duyệt phần thanh toán theo catalog.

| Cột | Kiểu | Đơn vị hoặc định dạng | Miền giá trị hợp lệ | Quy tắc (mã) | Chiều ODCS |
|---|---|---|---|---|---|
| chuyen_di.gia_cuoc_vnd | Số nguyên | Đồng Việt Nam | Không âm, bắt buộc nếu hoàn thành. Giá 0 hợp lệ với FREE100; ngoài ngoại lệ đã biết cần kiểm chứng. Giá dương dưới 5.000 VND khi không có mã khuyến mãi cần rà soát. | DQ-R01, DQ-R02, DQ-R07 | accuracy, completeness, conformity |
| chuyen_di.trang_thai | Chuỗi | Mã phân loại có gạch dưới | `hoan_thanh` hoặc `huy`. Chuyến hoàn thành cần có thời điểm kết thúc và trình tự thời gian hợp lệ. | DQ-R03, DQ-R04, DQ-R14 | conformity, consistency, completeness |
| chuyen_di.tai_xe_id | Chuỗi | TX và 4 chữ số | Phải có mã chuẩn ở chuyến hoàn thành. Có thể trống nếu hủy trước khi gán tài xế. | DQ-R05, DQ-R06 | completeness, uniqueness |
| chuyen_di.kenh | Chuỗi | Mã phân loại | `ung_dung`, `doi_tac` hoặc `doanh_nghiep`. | DQ-R08 | conformity |
| thanh_toan.so_tien | Số nguyên | Đồng Việt Nam cho khoản thu | Khoản thu thành công phải có số tiền không âm. Đối chiếu cước với khoản thu đơn lẻ trong phạm vi DQ-R10, dung sai đề xuất 1.000 VND. | DQ-R10, DQ-R15 | consistency, conformity |
| thanh_toan.don_vi | Chuỗi | Mã tiền tệ viết hoa | `VND` bắt buộc với giao dịch `thanh_cong`. | DQ-R09 | conformity |

## Thay đổi và vi phạm

**Số ngày báo trước khi đổi kiểu hoặc đơn vị:** 14

Bên cung cấp gửi schema mới, mẫu dữ liệu và ngày hiệu lực. Steward đối chiếu mẫu và Trưởng Data Engineering chạy bộ kiểm trước khi owner duyệt thời điểm chuyển.

**Khi bên cung cấp vi phạm hợp đồng, ai quyết định chặn pipeline:** Trưởng khối Tài chính quyết định chặn công bố doanh thu với lỗi thanh toán. Trưởng khối Vận hành quyết định chặn với lỗi chuyến đi ảnh hưởng báo cáo hoặc thưởng tài xế. Trưởng Data Engineering thực thi và báo bên dùng.

**dbt contract có bắt được đổi đơn vị không:** Kiểm kiểu số nguyên vẫn nhận `74000` và `74`. DQ-R09 phát hiện sai nhãn đơn vị và DQ-R10 phát hiện lệch cước trong tập đối chiếu ngay cả khi nhãn nguồn vẫn ghi VND.
