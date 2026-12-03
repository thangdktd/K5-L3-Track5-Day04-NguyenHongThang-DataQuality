# Nhật ký sự cố chất lượng dữ liệu · Cá nhân · @congcoderht

### DQ-1 · Thanh toán nghìn đồng bị cộng như đồng vào doanh thu kênh đối tác

| Trường | Giá trị |
|---|---|
| Quy tắc trượt | DQ-R09 · Thu thành công theo đơn vị VND |
| Phát hiện lúc, bởi | 03/12/2026 · kiểm tra Codex với `profile.py`, trên lô trích 30/11/2026 06:00 |
| Mức độ | 1 · hụt doanh thu kênh đối tác, có thể làm sai quyết định phân bổ ngân sách |
| Owner | Trưởng khối Tài chính |
| SLA | 2 giờ kể từ lúc phát hiện, đề xuất cho lab |
| Ảnh hưởng | Marketing và Giám đốc Kinh doanh dùng `doanh_thu_theo_kenh.doanh_thu_vnd`; Steward dữ liệu doanh thu và Trưởng Data Engineering khoanh vùng và đối chiếu |
| Trạng thái | mới · chờ nhóm và owner duyệt bản nháp |

**Dữ kiện:** D1 Pipeline hiện ghi 6.436.512 VND cho kênh `doi_tac`. D2 Có 15 thanh toán thành công ghép chuyến hoàn thành của đối tác HK02, đơn vị `nghin_VND`, tổng số thô 1.512. D3 Ví dụ TT:10 ghi `160,nghin_VND`, chuyến CX48011 ghi 160.000 VND. D4 Bước 02 chỉ giữ trạng thái `thanh_cong`, chép nguyên `so_tien` và `don_vi`. D5 Bước 03 nối theo mã chuyến và cộng trực tiếp `SUM(t.so_tien)`.

Bằng chứng [hồ sơ tuần 48](bang-chung/chang-2-lan-1.txt), [đối chiếu SQLite](bang-chung/doi-chieu-dq-1.txt), [bước 02](../du-lieu/sql/02_stg_thanh_toan.sql), [bước 03](../du-lieu/sql/03_doanh_thu_theo_kenh.sql).

**5 lần vì sao**

1. Vì sao tổng doanh thu bị thấp? Phần thanh toán mang nhãn nghìn đồng đang đóng góp 1.512 vào một tổng được gắn nhãn VND. Chỉ xét riêng lỗi này, phần đó tương ứng 1.512.000 VND (D1, D2).
2. Vì sao số đưa vào phép cộng nhỏ hơn 1.000 lần? Một số dòng HK02 biểu diễn khoản thu theo nghìn đồng, như cặp 160 với 160.000 (D2, D3).
3. Vì sao giá trị thô xuất hiện trong bảng staging? Điều kiện của bước 02 chỉ lọc thanh toán thành công nên cả 15 dòng có thể đi tiếp với số và đơn vị ban đầu (D2, D4).
4. Vì sao bảng tổng không điều chỉnh theo đơn vị? Bước 03 dùng phép nối và tổng trên số tiền, không tham chiếu cột đơn vị khi tính doanh thu (D4, D5).
5. Vì sao lỗi có thể đi qua cả hai bước mà vẫn có kết quả? Trong SQL cung cấp, chưa có điểm kiểm tra đơn vị ở đầu vào staging hoặc trước tổng hợp. Phép cộng vẫn nhận các số nguyên và tạo bảng doanh thu (D4, D5).

**Nguyên nhân gốc:** Luồng SQL hiện tại thiếu điểm kiểm tra đơn vị tiền trước khi tổng hợp. Nguyên nhân việc nguồn HK02 gửi nghìn đồng cần xác minh.

**Nhánh xương cá:** Hệ thống · thiếu kiểm soát đơn vị trong đường nạp.

**Sửa ở nguồn:** Đề xuất Tài chính yêu cầu bên cung cấp phát hành lại lô theo VND nguyên với nhãn `VND`, đối chiếu mẫu và tổng với sổ thanh toán trước khi nạp lại. Giữ bản trích làm bằng chứng.

**Quy tắc mới:** DQ-R09 yêu cầu 0 khoản thu thành công thiếu đơn vị hoặc có đơn vị khác VND. Chặn công bố doanh thu khi trượt và thông báo Marketing.

**Cần hỏi thêm:** Steward dữ liệu doanh thu và bên cung cấp HK02 xác minh phiên bản schema, thời điểm bắt đầu gửi nghìn đồng và chứng từ gốc. Trưởng Data Engineering kiểm tra log nạp lại. Trưởng khối Tài chính duyệt phạm vi ảnh hưởng và tiêu chí đóng.
