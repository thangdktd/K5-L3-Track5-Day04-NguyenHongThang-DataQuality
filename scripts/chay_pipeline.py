#!/usr/bin/env python3
"""Chạy pipeline nhỏ của CaseCo trên dữ liệu tuần 48 bằng SQLite có sẵn trong Python.

    python3 scripts/chay_pipeline.py

1. Nạp ``du-lieu/chuyen_di_tuan48.csv`` và ``du-lieu/thanh_toan_tuan48.csv`` thành hai bảng.
2. Chạy lần lượt ``du-lieu/sql/01_*.sql`` … ``04_*.sql``.
3. In doanh thu theo kênh (dashboard của Marketing) và vài đặc trưng tài xế (mô hình của Data Science).
4. In tên cột của mọi bảng: dùng đúng các tên này khi vẽ lineage cấp cột.

Dùng để thấy một lỗi ở nguồn đi tới đâu: sửa một dòng CSV (trên bản sao) rồi chạy lại.
"""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from labkit import dulieu  # noqa: E402


def so(n) -> str:
    return f"{int(n or 0):,}".replace(",", ".")


def main() -> int:
    conn = dulieu.load_db(ROOT / dulieu.CHUYEN_DI, ROOT / dulieu.THANH_TOAN)
    try:
        for name in dulieu.run_pipeline(conn, ROOT / dulieu.PIPELINE_DIR):
            print(f"  đã chạy du-lieu/sql/{name}")
    except Exception as e:  # noqa: BLE001 - in lỗi SQLite cho học viên
        print(f"LỖI khi chạy pipeline: {e}")
        return 1

    print("\nDoanh thu theo kênh, tổng tuần 48 (doanh_thu_theo_kenh)\n")
    print(f"{'Kênh':<16} {'Số chuyến':>9} {'Doanh thu (đồng)':>18}")
    for kenh, n, dt in conn.execute(
            "SELECT kenh, SUM(so_chuyen), SUM(doanh_thu_vnd) FROM doanh_thu_theo_kenh GROUP BY kenh ORDER BY kenh"):
        print(f"{str(kenh):<16} {so(n):>9} {so(dt):>18}")

    print("\nNăm tài xế có giá trung bình thấp nhất (dac_trung_tai_xe)\n")
    print(f"{'Tài xế':<12} {'Chuyến đặt':>10} {'Tỷ lệ hủy':>10} {'Giá TB (đồng)':>14}")
    for tx, n, huy, gia in conn.execute(
            "SELECT tai_xe_id, so_chuyen_dat, ty_le_huy, gia_tb_vnd FROM dac_trung_tai_xe "
            "WHERE gia_tb_vnd IS NOT NULL ORDER BY gia_tb_vnd LIMIT 5"):
        print(f"{tx:<12} {n:>10} {huy:>10.2f} {so(gia):>14}")

    print("\nCột của từng bảng (dùng khi vẽ lineage cấp cột)\n")
    for t, cols in dulieu.columns(conn).items():
        print(f"  {t}: {', '.join(cols)}")
    conn.close()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
