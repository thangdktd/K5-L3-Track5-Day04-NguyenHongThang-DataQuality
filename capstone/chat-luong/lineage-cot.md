# Lineage cấp cột · Cá nhân · @congcoderht

Các cạnh bám theo [bốn bước SQL gốc](../../du-lieu/sql). Kiểu `INDIRECT` ghi phụ thuộc vào điều kiện lọc, ghép, nhóm hoặc nhánh tính toán.

| Cột đích | Cột nguồn | Loại | Kiểu con | Bước SQL |
|---|---|---|---|---|
| stg_chuyen_di.chuyen_id | chuyen_di.chuyen_id | DIRECT | IDENTITY | 01_stg_chuyen_di.sql |
| stg_chuyen_di.chuyen_id | chuyen_di.trang_thai | INDIRECT | FILTER | 01_stg_chuyen_di.sql |
| stg_chuyen_di.gia_cuoc_vnd | chuyen_di.gia_cuoc_vnd | DIRECT | IDENTITY | 01_stg_chuyen_di.sql |
| stg_chuyen_di.gia_cuoc_vnd | chuyen_di.trang_thai | INDIRECT | FILTER | 01_stg_chuyen_di.sql |
| stg_chuyen_di.kenh | chuyen_di.kenh | DIRECT | IDENTITY | 01_stg_chuyen_di.sql |
| stg_chuyen_di.ket_thuc_luc | chuyen_di.ket_thuc_luc | DIRECT | IDENTITY | 01_stg_chuyen_di.sql |
| stg_thanh_toan.chuyen_id | thanh_toan.chuyen_id | DIRECT | IDENTITY | 02_stg_thanh_toan.sql |
| stg_thanh_toan.so_tien | thanh_toan.so_tien | DIRECT | IDENTITY | 02_stg_thanh_toan.sql |
| stg_thanh_toan.so_tien | thanh_toan.trang_thai | INDIRECT | FILTER | 02_stg_thanh_toan.sql |
| stg_thanh_toan.don_vi | thanh_toan.don_vi | DIRECT | IDENTITY | 02_stg_thanh_toan.sql |
| doanh_thu_theo_kenh.ngay | stg_chuyen_di.ket_thuc_luc | DIRECT | TRANSFORMATION | 03_doanh_thu_theo_kenh.sql |
| doanh_thu_theo_kenh.kenh | stg_chuyen_di.kenh | DIRECT | IDENTITY | 03_doanh_thu_theo_kenh.sql |
| doanh_thu_theo_kenh.doanh_thu_vnd | stg_thanh_toan.so_tien | DIRECT | AGGREGATION | 03_doanh_thu_theo_kenh.sql |
| doanh_thu_theo_kenh.doanh_thu_vnd | stg_thanh_toan.chuyen_id | INDIRECT | JOIN | 03_doanh_thu_theo_kenh.sql |
| doanh_thu_theo_kenh.doanh_thu_vnd | stg_chuyen_di.chuyen_id | INDIRECT | JOIN | 03_doanh_thu_theo_kenh.sql |
| doanh_thu_theo_kenh.doanh_thu_vnd | stg_chuyen_di.ket_thuc_luc | INDIRECT | GROUP_BY | 03_doanh_thu_theo_kenh.sql |
| doanh_thu_theo_kenh.doanh_thu_vnd | stg_chuyen_di.kenh | INDIRECT | GROUP_BY | 03_doanh_thu_theo_kenh.sql |
| doanh_thu_theo_kenh.so_chuyen | stg_thanh_toan.chuyen_id | INDIRECT | JOIN | 03_doanh_thu_theo_kenh.sql |
| doanh_thu_theo_kenh.so_chuyen | stg_chuyen_di.chuyen_id | INDIRECT | JOIN | 03_doanh_thu_theo_kenh.sql |
| dac_trung_tai_xe.tai_xe_id | chuyen_di.tai_xe_id | DIRECT | IDENTITY | 04_dac_trung_tai_xe.sql |
| dac_trung_tai_xe.so_chuyen_dat | chuyen_di.tai_xe_id | INDIRECT | FILTER | 04_dac_trung_tai_xe.sql |
| dac_trung_tai_xe.so_chuyen_dat | chuyen_di.tai_xe_id | INDIRECT | GROUP_BY | 04_dac_trung_tai_xe.sql |
| dac_trung_tai_xe.ty_le_huy | chuyen_di.trang_thai | INDIRECT | CONDITIONAL | 04_dac_trung_tai_xe.sql |
| dac_trung_tai_xe.gia_tb_vnd | chuyen_di.gia_cuoc_vnd | DIRECT | AGGREGATION | 04_dac_trung_tai_xe.sql |
| dac_trung_tai_xe.gia_tb_vnd | chuyen_di.trang_thai | INDIRECT | CONDITIONAL | 04_dac_trung_tai_xe.sql |
| dac_trung_tai_xe.chuyen_cuoi_luc | chuyen_di.ket_thuc_luc | DIRECT | AGGREGATION | 04_dac_trung_tai_xe.sql |

## Phân tích tác động

**Thay đổi:** HK02 ghi `thanh_toan.so_tien` theo nghìn đồng trong 15 thanh toán đã ghép chuyến hoàn thành tuần 48.

**Cột hạ nguồn bị ảnh hưởng:** `thanh_toan.so_tien` đi qua `stg_thanh_toan.so_tien` vào `doanh_thu_theo_kenh.doanh_thu_vnd`. Với riêng lỗi này, tổng kênh `doi_tac` từ 6.436.512 VND lên 7.947.000 VND nếu các dòng được quy đổi đúng, chênh 1.510.488 VND. Cột `don_vi` được giữ ở staging nhưng tổng tiền ở bước 03 chưa đọc cột này. [Đối chiếu DQ-1](../../ngay-04/bang-chung/doi-chieu-dq-1.txt).

**Báo cho:** Trưởng khối Tài chính, Steward dữ liệu doanh thu, Marketing, Giám đốc Kinh doanh, và Trưởng Data Engineering.

**Chặn, cảnh báo hay cách ly:** Chặn công bố bảng doanh thu khi DQ-R09 trượt. Nạp lại sau khi Tài chính xác nhận khoản thu và đơn vị.

**Vì sao:** Dashboard dùng để phân bổ ngân sách. Mức hụt do riêng điều kiện sai đơn vị là khoảng 19,0% so với tổng tính lại trên cùng phạm vi.

## Chất lượng cho mô hình

**Đặc trưng nào bị lỗi tuần 48 làm sai, và sai theo hướng nào:** Bước 04 gộp theo đúng chuỗi mã tài xế. `TX0023` có 4 lượt đặt và 25% hủy, còn `TX0023-B` có 3 lượt và 0% hủy. Nếu ánh xạ nghiệp vụ xác nhận cùng tài xế, dùng hai hồ sơ sẽ đánh thiếu lượt đặt ở mã chuẩn. Cước âm của `CX48104` hạ `gia_tb_vnd` của `TX0010` xuống 52.875 VND trên đầu ra hiện tại.

**Lệch giữa lúc huấn luyện và lúc chạy:** Nếu dữ liệu huấn luyện chuẩn hóa mã tài xế hoặc trạng thái mà bước 04 lúc chấm điểm đọc trực tiếp bảng gốc, cùng một tập chuyến sẽ sinh số lượt, tỷ lệ hủy và cước trung bình khác nhau. Dùng chung logic mapping, lọc và tổng hợp, rồi đối chiếu đặc trưng giữa hai luồng trên cùng ảnh chụp.

**Quy tắc nào của nhóm nên chạy trước bước 4:** DQ-R02, DQ-R03, DQ-R05, DQ-R06, DQ-R07, DQ-R12 và DQ-R13. Khi dữ liệu lỗi cần khoanh vùng, vẫn lưu số lượt bị loại để đánh giá tác động lên đặc trưng.
