-- Bản nháp AI do Codex soạn, chưa được học viên duyệt.
-- Quy tắc tổng quát, không hardcode ID hoặc ngày. :ngay_trich do runner cung cấp.

-- DQ-R01 | Đầy đủ | chuyen_di.gia_cuoc_vnd
-- Chuyến hoàn thành mỗi lần trích. Ngưỡng đề xuất: ≤ 0,5% chuyến hoàn thành.
SELECT COUNT(*) FROM chuyen_di WHERE trang_thai='hoan_thanh' AND gia_cuoc_vnd IS NULL;

-- DQ-R02 | Chính xác | chuyen_di.gia_cuoc_vnd
-- Chuyến hoàn thành không khuyến mãi, giá dương; chỉ sàng lọc nghi vấn. Ngưỡng đề xuất: 0 dòng nghi vấn dưới 5000 VND chưa được đối soát.
SELECT COUNT(*) FROM chuyen_di WHERE trang_thai='hoan_thanh' AND gia_cuoc_vnd>0 AND gia_cuoc_vnd<5000 AND COALESCE(TRIM(ma_khuyen_mai),'')='';

-- DQ-R03 | Hợp lệ | chuyen_di.trang_thai
-- Tất cả chuyến mỗi lần trích. Ngưỡng đề xuất: 0 dòng ngoài miền.
SELECT COUNT(*) FROM chuyen_di WHERE trang_thai IS NULL OR trang_thai NOT IN ('hoan_thanh','huy');

-- DQ-R04 | Nhất quán | chuyen_di.trang_thai
-- Chuyến hoàn thành có hai thời điểm phân tích được. Ngưỡng đề xuất: 0 dòng kết thúc trước đặt.
SELECT COUNT(*) FROM chuyen_di WHERE trang_thai='hoan_thanh' AND julianday(ket_thuc_luc)<julianday(dat_luc);

-- DQ-R05 | Đầy đủ | chuyen_di.tai_xe_id
-- Chuyến hoàn thành, không áp cho hủy trước nhận. Ngưỡng đề xuất: 0 dòng thiếu tài xế.
SELECT COUNT(*) FROM chuyen_di WHERE trang_thai='hoan_thanh' AND (tai_xe_id IS NULL OR TRIM(tai_xe_id)='');

-- DQ-R06 | Hợp lệ | chuyen_di.tai_xe_id
-- Mã không NULL, chỉ kiểm định dạng đề xuất, không kết luận trùng người. Ngưỡng đề xuất: 0 mã ngoài mẫu chưa được master xác nhận.
SELECT COUNT(*) FROM chuyen_di WHERE tai_xe_id IS NOT NULL AND NOT (tai_xe_id GLOB 'TX[0-9][0-9][0-9][0-9]');

-- DQ-R07 | Hợp lệ | chuyen_di.kenh
-- Kênh có giá trị trên mọi chuyến. Ngưỡng đề xuất: 0 giá trị ngoài miền.
SELECT COUNT(*) FROM chuyen_di WHERE kenh IS NOT NULL AND kenh NOT IN ('ung_dung','doi_tac','doanh_nghiep');

-- DQ-R08 | Đầy đủ | chuyen_di.kenh
-- Tất cả chuyến. Ngưỡng đề xuất: 0 dòng thiếu kênh.
SELECT COUNT(*) FROM chuyen_di WHERE kenh IS NULL OR TRIM(kenh)='';

-- DQ-R09 | Nhất quán | thanh_toan.don_vi
-- Thanh toán thành công đưa vào tổng doanh thu VND. Ngưỡng đề xuất: 0 dòng sai hoặc thiếu đơn vị VND.
SELECT COUNT(*) FROM thanh_toan WHERE trang_thai='thanh_cong' AND (don_vi IS NULL OR don_vi<>'VND');

-- DQ-R10 | Chính xác | thanh_toan.so_tien
-- Chuyến hoàn thành duy nhất, giá không âm, không khuyến mãi, có thanh toán VND đầy đủ; cần xác nhận đã đối soát xong và không hoàn tiền. Ngưỡng đề xuất: 0 chuyến lệch VND sau đối soát.
SELECT COUNT(*) FROM chuyen_di AS c WHERE c.trang_thai='hoan_thanh' AND c.gia_cuoc_vnd>=0 AND COALESCE(TRIM(c.ma_khuyen_mai),'')='' AND (SELECT COUNT(*) FROM chuyen_di AS d WHERE d.chuyen_id=c.chuyen_id)=1 AND EXISTS (SELECT 1 FROM thanh_toan AS t WHERE t.chuyen_id=c.chuyen_id AND t.trang_thai='thanh_cong') AND NOT EXISTS (SELECT 1 FROM thanh_toan AS t WHERE t.chuyen_id=c.chuyen_id AND t.trang_thai='thanh_cong' AND (t.don_vi IS NULL OR t.don_vi<>'VND' OR t.so_tien IS NULL)) AND (SELECT SUM(t.so_tien) FROM thanh_toan AS t WHERE t.chuyen_id=c.chuyen_id AND t.trang_thai='thanh_cong')<>c.gia_cuoc_vnd;

-- DQ-R11 | Duy nhất | chuyen_di.chuyen_id
-- Tất cả khóa không NULL; số dòng dư n-1. Ngưỡng đề xuất: 0 dòng dư.
SELECT COALESCE(SUM(n-1),0) FROM (SELECT COUNT(*) AS n FROM chuyen_di WHERE chuyen_id IS NOT NULL GROUP BY chuyen_id HAVING COUNT(*)>1);

-- DQ-R12 | Kịp thời | chuyen_di.ghi_nhan_luc
-- Chuyến hoàn thành có hai mốc phân tích được; chưa bao gồm thiếu mốc. Ngưỡng đề xuất: 0 dòng ghi nhận trễ hơn 24 giờ.
SELECT COUNT(*) FROM chuyen_di WHERE trang_thai='hoan_thanh' AND (julianday(ghi_nhan_luc)-julianday(ket_thuc_luc))*24>24;

-- DQ-R13 | Kịp thời | chuyen_di.ket_thuc_luc
-- Mọi dòng có thời điểm kết thúc phân tích được. Ngưỡng đề xuất: 0 dòng kết thúc sau mốc trích.
SELECT COUNT(*) FROM chuyen_di WHERE julianday(ket_thuc_luc)>julianday(:ngay_trich);

-- DQ-R14 | Đầy đủ | chuyen_di.ket_thuc_luc
-- Chuyến hoàn thành. Ngưỡng đề xuất: 0 dòng thiếu thời điểm kết thúc.
SELECT COUNT(*) FROM chuyen_di WHERE trang_thai='hoan_thanh' AND (ket_thuc_luc IS NULL OR TRIM(ket_thuc_luc)='');

-- DQ-R15 | Nhất quán | thanh_toan.chuyen_id
-- Tất cả thanh toán; NOT EXISTS tránh nhân dòng do khóa nguồn trùng. Ngưỡng đề xuất: 0 dòng mồ côi.
SELECT COUNT(*) FROM thanh_toan AS t WHERE t.chuyen_id IS NULL OR NOT EXISTS (SELECT 1 FROM chuyen_di AS c WHERE c.chuyen_id=t.chuyen_id);

-- DQ-R16 | Duy nhất | thanh_toan.thanh_toan_id
-- Tất cả khóa thanh toán không NULL; số dòng dư. Ngưỡng đề xuất: 0 dòng dư.
SELECT COALESCE(SUM(n-1),0) FROM (SELECT COUNT(*) AS n FROM thanh_toan WHERE thanh_toan_id IS NOT NULL GROUP BY thanh_toan_id HAVING COUNT(*)>1);

-- DQ-R17 | Hợp lệ | chuyen_di.gia_cuoc_vnd
-- Giá cước không NULL; giá 0 được giữ để xét khuyến mãi. Ngưỡng đề xuất: 0 dòng âm.
SELECT COUNT(*) FROM chuyen_di WHERE gia_cuoc_vnd<0;

-- DQ-R18 | Kịp thời | thanh_toan.thoi_diem
-- Thời điểm thanh toán phân tích được. Ngưỡng đề xuất: 0 dòng sau mốc trích.
SELECT COUNT(*) FROM thanh_toan WHERE julianday(thoi_diem)>julianday(:ngay_trich);
