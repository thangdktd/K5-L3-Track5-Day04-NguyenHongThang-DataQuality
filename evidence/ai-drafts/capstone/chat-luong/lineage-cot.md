# Lineage cột, bản nháp AI

Nguồn: Codex phân tích bốn SQL gốc Day 04 commit d2f996d78452e5b0a562befed6386c5ed957a0d9. Chưa được học viên duyệt. Bước SQL và biểu thức dưới đây là căn cứ từng cạnh, không dựa trên pipeline đã sửa.

| Cột đích | Cột nguồn | Loại | Kiểu con | Bước SQL |
|---|---|---|---|---|
| stg_chuyen_di.chuyen_id | chuyen_di.chuyen_id | DIRECT | IDENTITY | 01_stg_chuyen_di.sql SELECT chuyen_id |
| stg_chuyen_di.gia_cuoc_vnd | chuyen_di.gia_cuoc_vnd | DIRECT | IDENTITY | 01_stg_chuyen_di.sql SELECT gia_cuoc_vnd |
| stg_chuyen_di.kenh | chuyen_di.kenh | DIRECT | IDENTITY | 01_stg_chuyen_di.sql SELECT kenh |
| stg_chuyen_di.ket_thuc_luc | chuyen_di.ket_thuc_luc | DIRECT | IDENTITY | 01_stg_chuyen_di.sql SELECT ket_thuc_luc |
| stg_chuyen_di.gia_cuoc_vnd | chuyen_di.trang_thai | INDIRECT | FILTER | 01_stg_chuyen_di.sql WHERE trang_thai |
| stg_chuyen_di.kenh | chuyen_di.trang_thai | INDIRECT | FILTER | 01_stg_chuyen_di.sql WHERE trang_thai |
| stg_thanh_toan.chuyen_id | thanh_toan.chuyen_id | DIRECT | IDENTITY | 02_stg_thanh_toan.sql SELECT chuyen_id |
| stg_thanh_toan.so_tien | thanh_toan.so_tien | DIRECT | IDENTITY | 02_stg_thanh_toan.sql SELECT so_tien |
| stg_thanh_toan.don_vi | thanh_toan.don_vi | DIRECT | IDENTITY | 02_stg_thanh_toan.sql SELECT don_vi |
| stg_thanh_toan.so_tien | thanh_toan.trang_thai | INDIRECT | FILTER | 02_stg_thanh_toan.sql WHERE trang_thai |
| doanh_thu_theo_kenh.ngay | stg_chuyen_di.ket_thuc_luc | DIRECT | TRANSFORMATION | 03_doanh_thu_theo_kenh.sql date(c.ket_thuc_luc) |
| doanh_thu_theo_kenh.kenh | stg_chuyen_di.kenh | DIRECT | IDENTITY | 03_doanh_thu_theo_kenh.sql c.kenh |
| doanh_thu_theo_kenh.doanh_thu_vnd | stg_thanh_toan.so_tien | DIRECT | AGGREGATION | 03_doanh_thu_theo_kenh.sql SUM(t.so_tien) |
| doanh_thu_theo_kenh.doanh_thu_vnd | stg_chuyen_di.chuyen_id | INDIRECT | JOIN | 03_doanh_thu_theo_kenh.sql ON t.chuyen_id=c.chuyen_id |
| doanh_thu_theo_kenh.doanh_thu_vnd | stg_thanh_toan.chuyen_id | INDIRECT | JOIN | 03_doanh_thu_theo_kenh.sql ON t.chuyen_id=c.chuyen_id |
| doanh_thu_theo_kenh.so_chuyen | stg_thanh_toan.chuyen_id | INDIRECT | JOIN | 03_doanh_thu_theo_kenh.sql COUNT(*) sau LEFT JOIN |
| doanh_thu_theo_kenh.doanh_thu_vnd | stg_chuyen_di.kenh | INDIRECT | GROUP_BY | 03_doanh_thu_theo_kenh.sql GROUP BY c.kenh |
| doanh_thu_theo_kenh.doanh_thu_vnd | stg_chuyen_di.ket_thuc_luc | INDIRECT | GROUP_BY | 03_doanh_thu_theo_kenh.sql GROUP BY date(c.ket_thuc_luc) |
| dac_trung_tai_xe.tai_xe_id | chuyen_di.tai_xe_id | DIRECT | IDENTITY | 04_dac_trung_tai_xe.sql SELECT tai_xe_id |
| dac_trung_tai_xe.ty_le_huy | chuyen_di.trang_thai | DIRECT | AGGREGATION | 04_dac_trung_tai_xe.sql AVG(CASE WHEN trang_thai='huy') |
| dac_trung_tai_xe.ty_le_huy | chuyen_di.trang_thai | INDIRECT | CONDITIONAL | 04_dac_trung_tai_xe.sql CASE WHEN trang_thai='huy' THEN 1 ELSE 0 |
| dac_trung_tai_xe.gia_tb_vnd | chuyen_di.gia_cuoc_vnd | DIRECT | AGGREGATION | 04_dac_trung_tai_xe.sql AVG(CASE WHEN ... THEN gia_cuoc_vnd END) |
| dac_trung_tai_xe.gia_tb_vnd | chuyen_di.trang_thai | INDIRECT | CONDITIONAL | 04_dac_trung_tai_xe.sql CASE WHEN trang_thai='hoan_thanh' |
| dac_trung_tai_xe.chuyen_cuoi_luc | chuyen_di.ket_thuc_luc | DIRECT | AGGREGATION | 04_dac_trung_tai_xe.sql MAX(ket_thuc_luc) |
| dac_trung_tai_xe.gia_tb_vnd | chuyen_di.tai_xe_id | INDIRECT | FILTER | 04_dac_trung_tai_xe.sql WHERE tai_xe_id IS NOT NULL |
| dac_trung_tai_xe.gia_tb_vnd | chuyen_di.tai_xe_id | INDIRECT | GROUP_BY | 04_dac_trung_tai_xe.sql GROUP BY tai_xe_id |

COUNT(*) phụ thuộc sự hiện diện của dòng, không đọc giá trị chuyen_id. Không tạo cạnh giá trị từ chuyen_id chỉ để đại diện cho đếm dòng. Phụ thuộc số dòng thuộc lineage cấp bảng và các cạnh INDIRECT lọc/nối/nhóm; bảng trên chỉ ghi các phụ thuộc cột có căn cứ trong biểu thức SQL.

## Phân tích tác động

**Thay đổi:** Nguồn thanh toán đổi đơn vị so_tien sang nghìn VND nhưng vẫn giữ kiểu số nguyên.

**Cột hạ nguồn bị ảnh hưởng:** thanh_toan.so_tien qua stg_thanh_toan.so_tien tới doanh_thu_theo_kenh.doanh_thu_vnd. SQL bước 3 cộng trực tiếp, không đọc don_vi để quy đổi. Thiếu cạnh giá trị từ don_vi là đúng với SQL hiện tại, nhưng hợp đồng vẫn phải kiểm đơn vị trước bước 2/3. Bước 4 chỉ đọc chuyen_di nên thay đổi riêng thanh_toan không trực tiếp thay đổi đặc trưng tài xế.

**Báo cho:** Trưởng khối Tài chính, Steward dữ liệu doanh thu, Trưởng Data Engineering và người dùng dashboard doanh thu. Phạm vi này dựa Owner nguồn và người dùng bước 3; chưa khai đã gửi thông báo.

**Chặn, cảnh báo hay cách ly:** chặn.

**Vì sao:** Đề xuất theo DQ-R09 để không cộng lẫn đơn vị vào quyết định tiền bạc. Owner cần duyệt; chưa thực thi chặn. DQ-R15 dùng NOT EXISTS để kiểm liên kết mà không bị nhân dòng, trong khi pipeline COUNT(*) có thể tăng khi khóa thanh toán không duy nhất.

## Chất lượng cho mô hình

**Đặc trưng nào bị lỗi tuần 48 làm sai, và sai theo hướng nào:** Chưa định lượng tác động từng lỗi vào mô hình. Theo biểu thức SQL, trạng thái ngoài miền có thể giảm số dòng tham gia gia_tb_vnd; mã tài xế phân mảnh có thể chia nhóm; trùng chuyến tăng so_chuyen_dat. Hướng thay đổi của trung bình cần tính từ dòng cụ thể, không suy đoán.

**Lệch giữa lúc huấn luyện và lúc chạy:** Nếu chỉ chuẩn hóa trạng thái ở bước 1, bước 4 đọc nguồn gốc và bỏ qua bước 1. Hai luồng có thể tính tập chuyến hoàn thành khác nhau, kéo lệch gia_tb_vnd/ty_le_huy. Phải kiểm cùng định nghĩa và cùng phiên bản phép biến đổi ở train và serve, không chỉ kiểm schema.

**Quy tắc nào của nhóm nên chạy trước bước 4:** Đề xuất DQ-R03, R04, R05, R06, R11, R13, R14, R17; R06 là cảnh báo chờ master, không tự gộp mã. Chưa tuyên bố sửa được train-serve skew chỉ từ bộ đếm SQL.
