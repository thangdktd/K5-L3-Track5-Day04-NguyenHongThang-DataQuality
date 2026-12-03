#!/usr/bin/env python3
"""Lập hồ sơ CSV CaseCo theo sáu chiều. Chỉ đọc, dùng thư viện chuẩn Python."""

import argparse
import csv
import math
import re
from collections import Counter
from datetime import datetime
from pathlib import Path

KENH = {"ung_dung", "doi_tac", "doanh_nghiep"}
TRANG_THAI = {"hoan_thanh", "huy"}
FMT = ("%Y-%m-%d %H:%M", "%Y-%m-%d %H:%M:%S")
CHIEU = ("Chính xác", "Đầy đủ", "Nhất quán", "Kịp thời", "Duy nhất", "Hợp lệ")


def ts(value):
    for fmt in FMT:
        try:
            return datetime.strptime(value, fmt)
        except ValueError:
            continue
    return None


def so(value):
    return int(value) if re.fullmatch(r"[+-]?[0-9]+", value) else None


def moc_trich(value):
    parsed = ts(value)
    if parsed is None:
        raise argparse.ArgumentTypeError("cần dạng YYYY-MM-DD HH:MM")
    return parsed


def doc_csv(path):
    with path.open(encoding="utf-8-sig", newline="") as source:
        reader = csv.DictReader(source)
        cols = reader.fieldnames or []
        rows = [
            {col: (row.get(col) or "").strip() for col in cols}
            for row in reader
        ]
    return set(cols), rows


def o_bang(value):
    return str(value).replace("|", "&#124;").replace("\r", " ").replace("\n", " ")


def ho_so_cot(path, cols, rows):
    print(f"# Hồ sơ: {path}")
    print(f"Số dòng: {len(rows)}")
    print("\n| cột | rỗng | số giá trị khác nhau | min | max |")
    print("|---|---|---|---|---|")
    for col in sorted(cols):
        values = [row[col] for row in rows if row[col]]
        nums = [so(value) for value in values]
        ordered = nums if nums and all(n is not None for n in nums) else values
        cells = (col, len(rows) - len(values), len(set(values)),
                 min(ordered, default=""), max(ordered, default=""))
        print("| " + " | ".join(map(o_bang, cells)) + " |")


def kiem_khoa(rows, col, prefix, findings):
    seen = {}
    for i, row in enumerate(rows, 1):
        value = row.get(col)
        if not value:
            continue
        if value in seen:
            findings.append((f"{prefix}{i}", "Duy nhất", "LOI", col,
                             f"{value} trùng với dòng {prefix}{seen[value]}"))
        else:
            seen[value] = i


def kiem_chuyen(cols, rows, trich, tre_gio):
    findings = []
    kiem_khoa(rows, "chuyen_id", "", findings)
    for i, row in enumerate(rows, 1):
        def add(chieu, muc, cot, message):
            findings.append((i, chieu, muc, cot, message))

        trang_thai = row.get("trang_thai", "")
        xong = trang_thai.replace(" ", "_") == "hoan_thanh"
        tx = row.get("tai_xe_id", "")
        if tx and not re.fullmatch(r"TX[0-9]{4}", tx):
            add("Duy nhất", "LOI", "tai_xe_id", f"{tx!r} không đúng mã chuẩn TX + 4 số")
        for col, allowed in (("kenh", KENH), ("trang_thai", TRANG_THAI)):
            if col in cols and row[col] not in allowed:
                add("Hợp lệ", "LOI", col, f"{row[col]!r} ngoài miền {sorted(allowed)}")
        gia_text = row.get("gia_cuoc_vnd", "")
        gia = so(gia_text)
        if gia_text and (gia is None or gia < 0):
            add("Hợp lệ", "LOI", "gia_cuoc_vnd", f"giá {gia_text!r} không là số nguyên không âm")
        if xong:
            for col in ("gia_cuoc_vnd", "tai_xe_id", "ket_thuc_luc"):
                if col in cols and not row[col]:
                    add("Đầy đủ", "LOI", col, f"chuyến hoàn thành thiếu {col}")
        promo = row.get("ma_khuyen_mai", "")
        if gia is not None and 0 < gia < 5000 and not promo:
            add("Chính xác", "NGHI_VAN", "gia_cuoc_vnd", f"giá {gia} VND, cần đối chiếu nguồn tính cước")
        if gia == 0 and xong:
            if promo == "FREE100":
                add("Chính xác", "GHI_CHU", "gia_cuoc_vnd", "giá 0 có mã FREE100 hợp lệ")
            else:
                add("Chính xác", "NGHI_VAN", "gia_cuoc_vnd", f"giá 0 với mã {promo!r}, cần xác minh miễn phí")
        times = {}
        for col in ("dat_luc", "ket_thuc_luc", "ghi_nhan_luc"):
            value = row.get(col, "")
            times[col] = ts(value)
            if value and times[col] is None:
                add("Hợp lệ", "LOI", col, f"thời điểm sai định dạng: {value!r}")
        dat, ket, ghi = (times[c] for c in ("dat_luc", "ket_thuc_luc", "ghi_nhan_luc"))
        if ket and trich and ket > trich:
            add("Hợp lệ", "LOI", "ket_thuc_luc", f"{ket:%Y-%m-%d %H:%M} sau mốc trích")
        if dat and ket and ket < dat:
            add("Nhất quán", "LOI", "ket_thuc_luc", f"kết thúc {ket:%Y-%m-%d %H:%M} trước đặt {dat:%Y-%m-%d %H:%M}")
        moc = ket or (dat if trang_thai == "huy" else None)
        if ghi and moc and (ghi - moc).total_seconds() > tre_gio * 3600:
            hours = (ghi - moc).total_seconds() / 3600
            add("Kịp thời", "LOI", "ghi_nhan_luc", f"trễ {hours:.1f} giờ (ngưỡng {tre_gio:g} giờ)")
    return findings


def kiem_thanh_toan(cols, payments, trips):
    findings = []
    kiem_khoa(payments, "thanh_toan_id", "TT:", findings)
    trip_counts = Counter(row.get("chuyen_id") for row in trips)
    by_id = {
        row["chuyen_id"]: row for row in trips
        if row.get("chuyen_id") and trip_counts[row["chuyen_id"]] == 1
    }
    pay_counts = Counter(row.get("chuyen_id") for row in payments if row.get("trang_thai") == "thanh_cong")
    for i, row in enumerate(payments, 1):
        def add(chieu, cot, message):
            findings.append((f"TT:{i}", chieu, "LOI", cot, message))

        success = row.get("trang_thai") == "thanh_cong"
        if success:
            for col in ("thanh_toan_id", "chuyen_id", "don_vi", "so_tien", "thoi_diem"):
                if col in cols and not row[col]:
                    add("Đầy đủ", col, f"thanh toán thành công thiếu {col}")
        dv = row.get("don_vi", "")
        if dv and dv != "VND":
            add("Hợp lệ", "don_vi", f"đơn vị {dv!r} khác VND")
        amount = so(row.get("so_tien", ""))
        if row.get("so_tien") and (amount is None or (success and amount < 0)):
            add("Hợp lệ", "so_tien", f"số tiền {row['so_tien']!r} sai miền của giao dịch")
        cid = row.get("chuyen_id")
        trip = by_id.get(cid, {})
        if not (success and dv == "VND" and amount is not None and amount >= 0
                and pay_counts[cid] == 1 and trip.get("trang_thai") == "hoan_thanh"
                and "ma_khuyen_mai" in trip and not trip["ma_khuyen_mai"]):
            continue
        fare = so(trip.get("gia_cuoc_vnd", ""))
        if fare is not None and fare >= 5000 and abs(amount - fare) > 1000:
            add("Nhất quán", "so_tien", f"{cid}: thanh toán {amount} lệch giá cước {fare} VND")
    return findings


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv", type=Path, help="CSV chuyến đi hoặc thanh toán")
    parser.add_argument("--thanh-toan", type=Path, help="CSV thanh toán bổ sung nếu tệp chính là chuyến đi")
    parser.add_argument("--ngay-trich", type=moc_trich, help="mặc định lấy ghi_nhan_luc lớn nhất")
    parser.add_argument("--tre-gio", type=float, default=2.0)
    args = parser.parse_args()
    if not math.isfinite(args.tre_gio) or args.tre_gio < 0:
        parser.error("--tre-gio phải là số giờ hữu hạn không âm")
    cols, rows = doc_csv(args.csv)
    trips = []
    coverage = []
    if {"thanh_toan_id", "so_tien"} <= cols and not args.thanh_toan:
        pay_cols, payments = cols, rows
        findings = []
        ho_so_cot(args.csv, cols, rows)
        coverage.append("Kịp thời ghi nhận và đối chiếu cước: không đo được với CSV thanh toán riêng.")
    elif {"chuyen_id", "gia_cuoc_vnd"} <= cols:
        trips = rows
        observed = (ts(r.get("ghi_nhan_luc", "")) for r in rows)
        trich = args.ngay_trich or max((t for t in observed if t), default=None)
        ho_so_cot(args.csv, cols, rows)
        if trich:
            moc = "cung cấp" if args.ngay_trich else "ghi_nhan_luc lớn nhất"
            coverage.append(f"Mốc trích {moc}: {trich:%Y-%m-%d %H:%M}.")
        else:
            coverage.append("Kết thúc sau mốc trích: không đo được do thiếu mốc trích.")
        missing = {"ghi_nhan_luc", "dat_luc", "ket_thuc_luc"} - cols
        if missing:
            coverage.append(f"Kịp thời: không đo được đầy đủ do thiếu cột {', '.join(sorted(missing))}.")
        findings = kiem_chuyen(cols, rows, trich, args.tre_gio)
        pay_cols, payments = set(), []
        if args.thanh_toan:
            pay_cols, payments = doc_csv(args.thanh_toan)
            if not {"thanh_toan_id", "so_tien"} <= pay_cols:
                parser.error("--thanh-toan cần CSV có thanh_toan_id và so_tien")
            print()
            ho_so_cot(args.thanh_toan, pay_cols, payments)
        else:
            coverage.append("Đối chiếu cước với khoản thu: không đo được do thiếu CSV thanh toán.")
    else:
        parser.error("cần CSV có chuyen_id và gia_cuoc_vnd, hoặc CSV có thanh_toan_id và so_tien")

    findings.extend(kiem_thanh_toan(pay_cols, payments, trips))
    print("\n## Phạm vi đo")
    for note in coverage:
        print(f"- {note}")
    print("\n## Phát hiện theo chiều")
    counts = Counter((row[1], row[2]) for row in findings)
    for dim in CHIEU:
        print(f"- {dim}: {counts[dim, 'LOI']} lỗi, {counts[dim, 'NGHI_VAN']} nghi vấn")
    print("\n## Chi tiết (số dòng dữ liệu, không tính dòng tiêu đề; TT: là file thanh toán)")
    print("| dòng | chiều | mức | cột | mô tả |")
    print("|---|---|---|---|---|")
    for row in findings:
        print("| " + " | ".join(map(o_bang, row)) + " |")


if __name__ == "__main__":
    main()
