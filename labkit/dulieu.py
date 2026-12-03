"""Nạp CSV của CaseCo vào SQLite trong bộ nhớ và chạy các quy tắc chất lượng của nhóm.

Quy ước (ghi trong handout 10):

* Bảng ``chuyen_di`` và ``thanh_toan`` có đúng tên cột như file CSV.
* Ô trống trong CSV thành ``NULL``. ``gia_cuoc_vnd`` và ``so_tien`` là INTEGER; mọi cột khác là TEXT,
  kể cả thời điểm (dạng ``YYYY-MM-DD HH:MM``, dùng được với ``datetime()`` và ``julianday()``).
* ``:ngay_trich`` là thời điểm trích dữ liệu, dùng được trong mọi truy vấn.
* Mỗi quy tắc trong ``dq_rules.sql`` mở đầu bằng một dòng ``-- DQ-R01 | Chiều | bang.cot`` và có
  đúng một câu ``SELECT`` trả về **một số: số dòng vi phạm**.

Chỉ dùng thư viện chuẩn của Python 3.9+.
"""
from __future__ import annotations

import csv
import re
import sqlite3
from dataclasses import dataclass
from pathlib import Path

CHUYEN_DI = "du-lieu/chuyen_di_tuan48.csv"
THANH_TOAN = "du-lieu/thanh_toan_tuan48.csv"
NGAY_TRICH = "2026-11-30 06:00"
PIPELINE_DIR = "du-lieu/sql"
INTEGER_COLS = {"gia_cuoc_vnd", "so_tien"}
DIMENSIONS = ("Chính xác", "Đầy đủ", "Nhất quán", "Kịp thời", "Duy nhất", "Hợp lệ")
#: DMBOK bổ sung "hợp lý" (so với chuẩn lịch sử); được chấp nhận nhưng không thay một trong sáu chiều.
EXTRA_DIMENSIONS = ("Hợp lý",)

_HEADER = re.compile(r"^--\s*(DQ-R\d{2,3})\s*\|\s*([^|]+?)\s*\|\s*([^|]+?)\s*$", re.M)


@dataclass
class Rule:
    code: str
    dimension: str
    cde: str
    sql: str


def norm_dim(s: str) -> str:
    """'hợp lệ', 'Hợp Lệ' → 'Hợp lệ'; giá trị lạ giữ nguyên để báo lỗi."""
    low = s.strip().lower()
    for d in DIMENSIONS + EXTRA_DIMENSIONS:
        if d.lower() == low:
            return d
    return s.strip()


def _create(conn: sqlite3.Connection, table: str, path: Path) -> None:
    with path.open(encoding="utf-8", newline="") as f:
        rows = list(csv.reader(f))
    head, body = rows[0], rows[1:]
    cols = ", ".join(f'"{c}" {"INTEGER" if c in INTEGER_COLS else "TEXT"}' for c in head)
    conn.execute(f'CREATE TABLE "{table}" ({cols})')
    marks = ", ".join("?" * len(head))
    conn.executemany(f'INSERT INTO "{table}" VALUES ({marks})',
                     [[(v if v.strip() != "" else None) for v in (r + [""] * len(head))[:len(head)]]
                      for r in body if any(x.strip() for x in r)])


def load_db(chuyen_di: str | Path, thanh_toan: str | Path) -> sqlite3.Connection:
    """SQLite trong bộ nhớ có hai bảng ``chuyen_di`` và ``thanh_toan``."""
    conn = sqlite3.connect(":memory:")
    _create(conn, "chuyen_di", Path(chuyen_di))
    _create(conn, "thanh_toan", Path(thanh_toan))
    conn.commit()
    return conn


def run_pipeline(conn: sqlite3.Connection, sql_dir: str | Path) -> list[str]:
    """Chạy lần lượt các file SQL của pipeline (tạo bảng phía sau). Trả về tên file đã chạy."""
    done = []
    for p in sorted(Path(sql_dir).glob("[0-9]*.sql")):
        conn.executescript(p.read_text(encoding="utf-8"))
        done.append(p.name)
    return done


def columns(conn: sqlite3.Connection) -> dict[str, list[str]]:
    """{bảng: [cột]} của mọi bảng hiện có."""
    out = {}
    for (t,) in conn.execute("SELECT name FROM sqlite_master WHERE type='table' ORDER BY name"):
        out[t] = [r[1] for r in conn.execute(f'PRAGMA table_info("{t}")')]
    return out


def parse_rules(text: str) -> list[Rule]:
    """Tách ``dq_rules.sql`` thành từng quy tắc theo dòng tiêu đề ``-- DQ-Rxx | chiều | cde``."""
    heads = list(_HEADER.finditer(text))
    out = []
    for i, m in enumerate(heads):
        end = heads[i + 1].start() if i + 1 < len(heads) else len(text)
        body = text[m.end():end]
        sql = "\n".join(ln for ln in body.splitlines() if not ln.strip().startswith("--")).strip()
        out.append(Rule(m.group(1), norm_dim(m.group(2)), m.group(3).strip(), sql))
    return out


_READ_ONLY = {sqlite3.SQLITE_SELECT, sqlite3.SQLITE_READ, sqlite3.SQLITE_FUNCTION,
              getattr(sqlite3, "SQLITE_RECURSIVE", 33)}


def _authorizer(action, *_):
    return sqlite3.SQLITE_OK if action in _READ_ONLY else sqlite3.SQLITE_DENY


def run_rule(conn: sqlite3.Connection, rule: Rule, ngay_trich: str = NGAY_TRICH) -> tuple[float | None, str]:
    """Chạy một quy tắc ở chế độ chỉ đọc. Trả về (số dòng vi phạm, lỗi hoặc '')."""
    sql = rule.sql.rstrip().rstrip(";").strip()
    if not sql:
        return None, "chưa có câu SELECT"
    if ";" in sql:
        return None, "mỗi quy tắc chỉ được một câu SELECT"
    if not re.match(r"(?is)^\s*(select|with)\b", sql):
        return None, "quy tắc phải là câu SELECT (hoặc WITH … SELECT)"
    conn.set_authorizer(_authorizer)
    try:
        rows = conn.execute(sql, {"ngay_trich": ngay_trich} if ":ngay_trich" in sql else {}).fetchall()
    except sqlite3.Error as e:
        return None, f"SQLite báo lỗi: {e}"
    finally:
        conn.set_authorizer(None)
    if len(rows) != 1 or len(rows[0]) != 1:
        return None, f"phải trả về đúng một số (đang trả {len(rows)} dòng)"
    v = rows[0][0]
    if v is None:
        v = 0
    if not isinstance(v, (int, float)):
        return None, f"kết quả phải là số, đang là {v!r}"
    return v, ""


def run_rules(sql_path: str | Path, chuyen_di: str | Path, thanh_toan: str | Path,
              ngay_trich: str = NGAY_TRICH) -> list[tuple[Rule, float | None, str]]:
    """Nạp dữ liệu rồi chạy mọi quy tắc trong file; dùng chung cho labkit và bộ chấm của coach."""
    conn = load_db(chuyen_di, thanh_toan)
    try:
        return [(r, *run_rule(conn, r, ngay_trich)) for r in parse_rules(Path(sql_path).read_text(encoding="utf-8"))]
    finally:
        conn.close()
