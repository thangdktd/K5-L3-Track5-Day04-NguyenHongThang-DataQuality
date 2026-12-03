-- DQ-R01 | Chính xác | chuyen_di.gia_cuoc_vnd
SELECT COUNT(*)
FROM chuyen_di
WHERE trang_thai = 'hoan_thanh'
  AND NULLIF(TRIM(ma_khuyen_mai), '') IS NULL
  AND TYPEOF(gia_cuoc_vnd) = 'integer'
  AND gia_cuoc_vnd > 0 AND gia_cuoc_vnd < 5000;

-- DQ-R02 | Đầy đủ | chuyen_di.gia_cuoc_vnd
SELECT COUNT(*)
FROM chuyen_di
WHERE trang_thai = 'hoan_thanh' AND gia_cuoc_vnd IS NULL;

-- DQ-R03 | Hợp lệ | chuyen_di.trang_thai
SELECT COUNT(*)
FROM chuyen_di
WHERE trang_thai IS NULL OR trang_thai NOT IN ('hoan_thanh', 'huy');

-- DQ-R04 | Nhất quán | chuyen_di.trang_thai
SELECT COUNT(*)
FROM chuyen_di
WHERE trang_thai = 'hoan_thanh'
  AND JULIANDAY(ket_thuc_luc) < JULIANDAY(dat_luc);

-- DQ-R05 | Đầy đủ | chuyen_di.tai_xe_id
SELECT COUNT(*)
FROM chuyen_di
WHERE trang_thai = 'hoan_thanh' AND NULLIF(TRIM(tai_xe_id), '') IS NULL;

-- DQ-R06 | Duy nhất | chuyen_di.tai_xe_id
SELECT COUNT(*)
FROM chuyen_di
WHERE NULLIF(TRIM(tai_xe_id), '') IS NOT NULL
  AND tai_xe_id NOT GLOB 'TX[0-9][0-9][0-9][0-9]';

-- DQ-R07 | Hợp lệ | chuyen_di.gia_cuoc_vnd
SELECT COUNT(*)
FROM chuyen_di
WHERE gia_cuoc_vnd IS NOT NULL
  AND (TYPEOF(gia_cuoc_vnd) != 'integer' OR gia_cuoc_vnd < 0);

-- DQ-R08 | Hợp lệ | chuyen_di.kenh
SELECT COUNT(*)
FROM chuyen_di
WHERE kenh IS NULL OR kenh NOT IN ('ung_dung', 'doi_tac', 'doanh_nghiep');

-- DQ-R09 | Hợp lệ | thanh_toan.don_vi
SELECT COUNT(*)
FROM thanh_toan
WHERE trang_thai = 'thanh_cong' AND (don_vi IS NULL OR don_vi != 'VND');

-- DQ-R10 | Nhất quán | thanh_toan.so_tien
WITH chuyen_duy_nhat AS (
    SELECT chuyen_id
    FROM chuyen_di
    GROUP BY chuyen_id
    HAVING COUNT(*) = 1
),
thu_duy_nhat AS (
    SELECT chuyen_id
    FROM thanh_toan
    WHERE trang_thai = 'thanh_cong'
    GROUP BY chuyen_id
    HAVING COUNT(*) = 1
)
SELECT COUNT(*)
FROM thanh_toan AS t
JOIN thu_duy_nhat AS u USING (chuyen_id)
JOIN chuyen_duy_nhat AS d USING (chuyen_id)
JOIN chuyen_di AS c ON c.chuyen_id = t.chuyen_id
WHERE t.trang_thai = 'thanh_cong' AND t.don_vi = 'VND'
  AND TYPEOF(t.so_tien) = 'integer' AND t.so_tien >= 0
  AND c.trang_thai = 'hoan_thanh'
  AND NULLIF(TRIM(c.ma_khuyen_mai), '') IS NULL
  AND TYPEOF(c.gia_cuoc_vnd) = 'integer' AND c.gia_cuoc_vnd >= 5000
  AND ABS(t.so_tien - c.gia_cuoc_vnd) > 1000;

-- DQ-R11 | Kịp thời | chuyen_di.ghi_nhan_luc
WITH moc AS (
    SELECT STRFTIME('%s', ghi_nhan_luc) AS da_ghi,
           STRFTIME('%s', CASE
               WHEN trang_thai = 'huy' AND ket_thuc_luc IS NULL THEN dat_luc
               ELSE ket_thuc_luc
           END) AS xay_ra
    FROM chuyen_di
)
SELECT COUNT(*)
FROM moc
WHERE CAST(da_ghi AS INTEGER) - CAST(xay_ra AS INTEGER) > 7200;

-- DQ-R12 | Duy nhất | chuyen_di.chuyen_id
SELECT COALESCE(SUM(n - 1), 0)
FROM (
    SELECT COUNT(*) AS n
    FROM chuyen_di
    WHERE chuyen_id IS NOT NULL
    GROUP BY chuyen_id
    HAVING COUNT(*) > 1
);

-- DQ-R13 | Hợp lệ | chuyen_di.ket_thuc_luc
SELECT COUNT(*)
FROM chuyen_di
WHERE JULIANDAY(ket_thuc_luc) > JULIANDAY(:ngay_trich);

-- DQ-R14 | Đầy đủ | chuyen_di.ket_thuc_luc
SELECT COUNT(*)
FROM chuyen_di
WHERE trang_thai = 'hoan_thanh' AND ket_thuc_luc IS NULL;

-- DQ-R15 | Hợp lệ | thanh_toan.so_tien
SELECT COUNT(*)
FROM thanh_toan
WHERE trang_thai = 'thanh_cong'
  AND (TYPEOF(so_tien) != 'integer' OR so_tien < 0);
