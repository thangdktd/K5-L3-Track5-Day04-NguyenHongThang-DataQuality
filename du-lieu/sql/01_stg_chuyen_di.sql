-- Bước 1 · Data Engineering chạy lúc 06:00 mỗi ngày.
-- Giữ các chuyến đã hoàn thành từ bảng chuyến đi của ứng dụng.
CREATE TABLE stg_chuyen_di AS
SELECT chuyen_id,
       tai_xe_id,
       kenh,
       doi_tac_id,
       dat_luc,
       ket_thuc_luc,
       gia_cuoc_vnd
FROM chuyen_di
WHERE trang_thai = 'hoan_thanh';
