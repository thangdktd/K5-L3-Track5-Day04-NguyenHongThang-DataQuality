-- Bước 3 · Data Engineering chạy lúc 06:00 mỗi ngày. Dashboard của Giám đốc Kinh doanh đọc bảng này.
-- Doanh thu mỗi ngày, mỗi kênh: số chuyến hoàn thành và tổng tiền thanh toán thành công.
CREATE TABLE doanh_thu_theo_kenh AS
SELECT date(c.ket_thuc_luc)        AS ngay,
       c.kenh                      AS kenh,
       COUNT(*)                    AS so_chuyen,
       COALESCE(SUM(t.so_tien), 0) AS doanh_thu_vnd
FROM stg_chuyen_di AS c
LEFT JOIN stg_thanh_toan AS t
       ON t.chuyen_id = c.chuyen_id
GROUP BY date(c.ket_thuc_luc), c.kenh;
