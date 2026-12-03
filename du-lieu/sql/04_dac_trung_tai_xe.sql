-- Bước 4 · Nhóm Khoa học dữ liệu chạy lúc 07:00 mỗi thứ Hai.
-- Đặc trưng tài xế cho mô hình chấm điểm tài xế (dùng để xếp chuyến ưu tiên và thưởng tuần).
-- Đọc thẳng bảng chuyến đi gốc, kể cả chuyến bị hủy.
CREATE TABLE dac_trung_tai_xe AS
SELECT tai_xe_id,
       COUNT(*)                                                       AS so_chuyen_dat,
       AVG(CASE WHEN trang_thai = 'huy' THEN 1.0 ELSE 0.0 END)        AS ty_le_huy,
       AVG(CASE WHEN trang_thai = 'hoan_thanh' THEN gia_cuoc_vnd END) AS gia_tb_vnd,
       MAX(ket_thuc_luc)                                              AS chuyen_cuoi_luc
FROM chuyen_di
WHERE tai_xe_id IS NOT NULL
GROUP BY tai_xe_id;
