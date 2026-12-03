"""``python3 -m labkit [--ngay-5 | --chay-luat] [ĐƯỜNG_DẪN]``: kiểm tra bài trước khi đẩy lên fork."""
from __future__ import annotations

import argparse
import sys

from labkit import dulieu
from labkit.submit import check_submission, run_rules_only


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(prog="python3 -m labkit", description="Kiểm tra bài Lab Ngày 4 trước khi nộp.")
    ap.add_argument("path", nargs="?", default=".", help="gốc repo của nhóm (mặc định: thư mục hiện tại)")
    mode = ap.add_mutually_exclusive_group()
    mode.add_argument("--ngay-5", action="store_true", help="kiểm theo mốc trước buổi Ngày 5")
    mode.add_argument("--chay-luat", action="store_true",
                      help="chỉ chạy capstone/chat-luong/dq_rules.sql và in số dòng vi phạm của từng quy tắc")
    ap.add_argument("--chuyen-di", help="file CSV chuyến đi khác (mặc định: dữ liệu tuần 48)")
    ap.add_argument("--thanh-toan", help="file CSV thanh toán khác (mặc định: dữ liệu tuần 48)")
    ap.add_argument("--ngay-trich", default=dulieu.NGAY_TRICH, help="thời điểm trích dữ liệu, dạng 'YYYY-MM-DD HH:MM'")
    args = ap.parse_args(argv)
    if args.chay_luat:
        return 0 if run_rules_only(args.path, args.chuyen_di, args.thanh_toan, args.ngay_trich) else 1
    return 0 if check_submission(args.path, ngay5=args.ngay_5) else 1


if __name__ == "__main__":
    sys.exit(main())
