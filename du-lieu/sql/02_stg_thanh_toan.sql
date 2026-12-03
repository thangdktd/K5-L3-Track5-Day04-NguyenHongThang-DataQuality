-- Bước 2 · Data Engineering chạy lúc 06:00 mỗi ngày.
-- Giữ các thanh toán thành công từ hệ thống thanh toán.
CREATE TABLE stg_thanh_toan AS
SELECT thanh_toan_id,
       chuyen_id,
       so_tien,
       don_vi,
       thoi_diem
FROM thanh_toan
WHERE trang_thai = 'thanh_cong';
