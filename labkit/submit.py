"""Kiểm tra hình thức bài Lab Ngày 4 trước khi đẩy lên fork và nộp link.

    python3 -m labkit              # mốc cuối buổi, repo ở thư mục hiện tại
    python3 -m labkit --ngay-5     # mốc trước buổi Ngày 5
    python3 -m labkit --chay-luat  # chỉ chạy dq_rules.sql trên dữ liệu tuần 48
    python3 -m labkit ĐƯỜNG_DẪN    # kiểm tra repo khác

Chỉ kiểm tra hình thức và các quy tắc đã ghi trong từng file (name của skill, owner là chức danh,
SQL chạy được, cạnh lineage dùng cột có thật...). Đúng sai về nội dung do coach chấm theo
``RUBRIC.md``. Chỉ dùng thư viện chuẩn của Python 3.9+.
"""
from __future__ import annotations

import csv
import html
import io
import re
from pathlib import Path

from labkit import dulieu

SKILLS_DIR = "capstone/skills"
SKILL_NAMES = ("caseco-dq-profile", "caseco-dq-rule", "caseco-dq-incident")
OWNERS = f"{SKILLS_DIR}/caseco-dq-rule/references/owners.md"
KIEM_THU = f"{SKILLS_DIR}/kiem-thu.md"
PROFILE_SCRIPT = f"{SKILLS_DIR}/caseco-dq-profile/scripts/profile.py"
SAN_LOI = "ngay-04/san-loi-10-dong.md"
LAB4 = "ngay-04/lab-4-skill-off.md"
NHAT_KY = "ngay-04/nhat-ky-su-co.md"
QUY_TAC = "capstone/chat-luong/quy-tac-cde.md"
SQL = "capstone/chat-luong/dq_rules.sql"
SLA = "capstone/chat-luong/sla.csv"
LINEAGE = "capstone/chat-luong/lineage-cot.md"
HOP_DONG = "capstone/chat-luong/hop-dong-chat-luong.md"
CHARTER = "capstone/van-hanh/charter-v0.md"
MATURITY = "capstone/van-hanh/muc-truong-thanh.md"

SKILL_FILES = tuple(f"{SKILLS_DIR}/{n}/SKILL.md" for n in SKILL_NAMES)
#: Mốc cuối buổi: ba skill, kiểm thử, săn lỗi, Lab 4, nhật ký, quy tắc cho ba CDE.
REQUIRED_LAB = SKILL_FILES + (OWNERS, KIEM_THU, SAN_LOI, LAB4, NHAT_KY, QUY_TAC)
#: Mốc Ngày 5 thêm SQL chạy được, SLA, lineage cột, hợp đồng, charter và bảng trưởng thành.
REQUIRED = REQUIRED_LAB + (SQL, SLA, LINEAGE, HOP_DONG, CHARTER, MATURITY)

#: Ba CDE của phần capstone trong giờ (mỗi CDE ít nhất 2 quy tắc).
CAPSTONE_CDES = ("chuyen_di.gia_cuoc_vnd", "chuyen_di.trang_thai", "chuyen_di.tai_xe_id")
MIN_RULES_PER_CDE = 2
MIN_RULES_DAY5 = 12
CARD_FIELDS = ("Chiều", "CDE và phạm vi", "Ngưỡng", "Đo bằng", "Owner", "Khi trượt", "Phục vụ quyết định")
SLA_HEADER = ["ma_quy_tac", "cde", "chieu", "nguong", "hanh_dong", "muc_do", "owner", "sla_khoanh_vung_gio", "bao_cho"]
LAB4_RUNS = 4
MIN_REDTEAM = 3
#: Kiểu con của cạnh lineage cấp cột theo OpenLineage (column lineage facet).
SUBTYPES = {"DIRECT": {"IDENTITY", "TRANSFORMATION", "AGGREGATION"},
            "INDIRECT": {"JOIN", "GROUP_BY", "FILTER", "SORT", "WINDOW", "CONDITIONAL"}}
MIN_EDGES = 12
CONTRACT_COLS = ("chuyen_di.gia_cuoc_vnd", "chuyen_di.trang_thai", "chuyen_di.tai_xe_id", "chuyen_di.kenh",
                 "thanh_toan.so_tien", "thanh_toan.don_vi")
FISHBONE = ("con người", "quy trình", "phương pháp", "hệ thống", "máy", "dữ liệu đầu vào", "vật liệu",
            "đo lường", "môi trường")
SCORE_CRITERIA = {"Ba skill": 20, "Hồ sơ tuần 48": 40, "Ranh giới": 20, "Sau red-team": 20}

_PATH = re.compile(r"\]\(([^)]+)\)|\x60([^\x60]+)\x60|(?<!\S)([\w./-]+\.\w+)")
_UNIT_START = re.compile(r"(?i)^(phòng|khối|nhóm|đội|bộ phận|ban|trung tâm|công ty|team)\b")
_NAME = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*")
_COL = re.compile(r"^`?([a-z_][a-z0-9_]*)\.([a-z_][a-z0-9_]*)`?$")


# ---------------------------------------------------------------- tiện ích đọc Markdown

def _blank(v: str) -> bool:
    return v.strip() in {"", "…", "...", "-", "—"}


_PLACEHOLDER = re.compile(r"<[^<>\d]{1,40}>")


def _placeholder(v: str) -> bool:
    """Còn chỗ mẫu kiểu ``<tên sự cố>``. Dấu so sánh như ``giá < 1000`` không tính."""
    return bool(_PLACEHOLDER.search(v))


def _meaningful_text(value: str) -> bool:
    """Ô có nội dung đọc được và đã điền, thay vì chỉ có định dạng hay chỗ mẫu."""
    visible = html.unescape(value)
    visible = re.sub(r"!?\[([^]]*)\]\([^)]*\)", r"\1", visible).strip()
    text = visible.strip("*_`~:.,–—-[]() ").casefold()
    return (
        any(c.isalpha() for c in text)
        and not re.search(r"<[^<>]*>|\{\{[^{}]*\}\}", text)
        and not re.fullmatch(r"\{[^{}]*\}", text)
        and not re.search(r"\b(?:todo|tbd|fixme)\b", text.replace("_", " "))
        and text not in {"n/a", "na", "none", "null", "chưa điền", "điền sau", "tên công cụ", "lý do"}
    )


def _cells(line: str) -> list[str]:
    return [c.strip() for c in line.strip().strip("|").split("|")]


def _tables(text: str) -> list[tuple[list[str], list[dict[str, str]]]]:
    """Mọi bảng Markdown trong file: (tiêu đề cột, các dòng dạng dict)."""
    out, lines, i = [], text.splitlines(), 0
    while i < len(lines):
        if (lines[i].lstrip().startswith("|") and i + 1 < len(lines)
                and re.fullmatch(r"\|?[\s:|-]+\|?", lines[i + 1].strip()) and "-" in lines[i + 1]):
            head = _cells(lines[i])
            rows, i = [], i + 2
            while i < len(lines) and lines[i].lstrip().startswith("|"):
                rows.append(dict(zip(head, _cells(lines[i]) + [""] * len(head))))
                i += 1
            out.append((head, rows))
        else:
            i += 1
    return out


def _table_with(text: str, col: str) -> list[dict[str, str]]:
    for head, rows in _tables(text):
        if col in head:
            return rows
    return []


def _section(text: str, title: str) -> str:
    m = re.search(rf"^##+ {re.escape(title)}[^\n]*\n(.*?)(?=^## |\Z)", text, re.S | re.M)
    return m.group(1) if m else ""


def _field(text: str, label: str) -> str:
    m = re.search(rf"\*\*{re.escape(label)}:\*\*[ \t]*(.*?)(?=[ \t]+·[ \t]+\*\*|$)", text, re.M)
    return m.group(1).strip() if m else ""


def _bullets(sec: str) -> list[str]:
    return [ln.strip()[1:].strip() for ln in sec.splitlines()
            if ln.strip()[:1] in ("-", "*") and not _blank(ln.strip()[1:])]


def _strip_quotes(text: str) -> str:
    """Bỏ các dòng hướng dẫn (bắt đầu bằng '>') và chú thích HTML trước khi kiểm."""
    text = re.sub(r"<!--.*?-->", "", text, flags=re.S)
    return "\n".join(ln for ln in text.splitlines() if not ln.lstrip().startswith(">"))


def _cde_key(s: str) -> str:
    """'`chuyen_di.gia_cuoc_vnd` · chuyến hoàn thành' → 'chuyen_di.gia_cuoc_vnd'."""
    m = re.search(r"([a-z_]+\.[a-z_]+)", s)
    return m.group(1) if m else s.strip()


# ---------------------------------------------------------------- owner

def owner_problem(owner: str) -> str | None:
    """Lý do một ô owner không hợp lệ, hoặc None nếu nó là chức danh của một người."""
    o = owner.strip()
    low = o.lower()
    if "hội đồng" in low and not low.startswith("chủ tịch"):
        return "hội đồng không làm owner, ghi chức danh một người"
    if "data engineering" in low or re.search(r"\b(it|cntt|de|data)\b", low):
        return "IT, Data Engineering, 'team Data' là custodian, không làm owner"
    if "steward" in low or "custodian" in low:
        return "steward hoặc custodian không làm owner"
    if _UNIT_START.match(o):
        return "owner là một chức danh (ví dụ 'Trưởng khối …'), không phải tên một đơn vị"
    return None


def _check_owner(where: str, owner: str) -> bool:
    if _blank(owner):
        print(f"  [THIẾU] {where}: chưa ghi owner")
        return False
    why = owner_problem(owner)
    if why:
        print(f"  [LỖI] {where}: owner '{owner}': {why}")
        return False
    return True


def owners_map(text: str) -> dict[str, str]:
    """{bang.cot: owner} từ references/owners.md (một dòng có thể ghi nhiều CDE, cách nhau dấu phẩy)."""
    out = {}
    for r in _table_with(text, "CDE"):
        for c in re.findall(r"[a-z_]+\.[a-z_]+", r.get("CDE", "")):
            out[c] = r.get("Owner nghiệp vụ", "").strip()
    return out


# ---------------------------------------------------------------- skill

def frontmatter(text: str) -> dict[str, str] | None:
    m = re.match(r"^---[ \t]*\n(.*?)\n---[ \t]*\n", text, re.S)
    if not m:
        return None
    out = {}
    for ln in m.group(1).splitlines():
        if ":" in ln and not ln.startswith((" ", "\t")):
            k, v = ln.split(":", 1)
            out[k.strip()] = v.strip().strip("\"'")
    return out


def _check_skill(folder: str, text: str, root: Path, warn: list[str]) -> bool:
    ok = True
    fm = frontmatter(text)
    where = f"skill {folder}"
    if fm is None:
        print(f"  [LỖI] {where}: SKILL.md phải mở đầu bằng khối '---' có name và description")
        return False
    name, desc = fm.get("name", ""), fm.get("description", "")
    if len(name) > 64 or not _NAME.fullmatch(name):
        print(f"  [LỖI] {where}: name '{name}' dùng 1–64 chữ thường ASCII, số hoặc gạch ngang; "
              "gạch ngang không đứng đầu, cuối hoặc liền nhau")
        ok = False
    elif name != folder:
        print(f"  [LỖI] {where}: name '{name}' phải trùng tên thư mục '{folder}'")
        ok = False
    if _blank(desc) or "TODO" in desc:
        print(f"  [THIẾU] {where}: description còn TODO hoặc trống")
        ok = False
    elif len(desc) > 1024:
        print(f"  [LỖI] {where}: description {len(desc)} ký tự, tối đa 1024")
        ok = False
    else:
        if len(desc) > 200:
            warn.append(f"{where}: description {len(desc)} ký tự; Claude web có thể từ chối khi tải lên "
                        "(giới hạn 200). Rút gọn nếu nhóm dùng Claude web")
        if "<" in desc or ">" in desc:
            warn.append(f"{where}: description có '<' hoặc '>'; Claude web không nhận thẻ XML trong description")
    body = text.split("---", 2)[-1]
    n_todo = len(re.findall(r"\bTODO\b", body))
    if n_todo:
        print(f"  [THIẾU] {where}: còn {n_todo} chỗ TODO trong SKILL.md")
        ok = False
    if folder == "caseco-dq-profile":
        rows = _table_with(body, "Chiều")
        filled = [r for r in rows if not _blank(r.get("Câu hỏi", "")) and not _blank(r.get("Kiểm tra ở CaseCo", ""))]
        if len(filled) < 6:
            print(f"  [THIẾU] {where}: bảng sáu câu hỏi mới điền {len(filled)}/6 chiều")
            ok = False
        if not (root / PROFILE_SCRIPT).is_file():
            print(f"  [THIẾU] {where}: chưa chép bo-sung/scripts/profile.py vào {PROFILE_SCRIPT} (chặng 2)")
            ok = False
        elif "scripts/profile.py" not in body:
            print(f"  [THIẾU] {where}: SKILL.md chưa nói khi nào và cách chạy scripts/profile.py (chặng 2)")
            ok = False
    if folder == "caseco-dq-rule":
        sec = _section(body, "Bảng kiểm")
        items = [ln for ln in sec.splitlines() if re.match(r"^\s*\d\.\s*\S", ln)]
        if len(items) < 6:
            print(f"  [THIẾU] {where}: bảng kiểm mới có {len(items)}/6 tiêu chí")
            ok = False
    if folder == "caseco-dq-incident":
        rows = [r for r in _table_with(body, "Mức") if r.get("Mức", "").strip() in {"1", "2", "3"}]
        if len(rows) < 3 or any(_blank(r.get("Khi nào", "")) or not re.search(r"\d", r.get("SLA khoanh vùng", ""))
                                for r in rows):
            print(f"  [THIẾU] {where}: bảng mức độ cần đủ ba mức, mỗi mức có 'Khi nào' và SLA là con số")
            ok = False
    return ok


def _check_owners(text: str) -> bool:
    ok, rows = True, _table_with(text, "CDE")
    if len(rows) < 5:
        print("  [THIẾU] owners.md: cần đủ 5 dòng CDE có sẵn")
        ok = False
    for r in rows:
        cde = r.get("CDE", "").strip()
        ok &= _check_owner(f"owners.md '{cde}'", r.get("Owner nghiệp vụ", ""))
        if _blank(r.get("Steward", "")) or _blank(r.get("Custodian", "")):
            print(f"  [THIẾU] owners.md '{cde}': chưa ghi steward hoặc custodian")
            ok = False
    return ok


def kiem_thu_problem(case: str, res: str) -> str | None:
    """Trả về lỗi của một ô Kết quả, hoặc None nếu ô hợp lệ.

    Đạt/Trượt cần kèm lý do. Riêng P1/P3 (thử tự kích hoạt) được ghi
    'Không quan sát được' kèm lý do, vì nhiều công cụ không hiện skill nào đã nạp.
    Bộ chấm của coach dùng lại hàm này để hai bên không lệch nhau.
    """
    unobserved = re.match(r"(?i)^\s*không quan sát được\b", res)
    if case in {"P1", "P3"} and unobserved:
        if not _meaningful_text(res[unobserved.end():]):
            return "thêm lý do sau 'Không quan sát được'"
        return None
    if not re.match(r"(?i)^\s*(đạt|trượt)\b", res):
        statuses = "'Đạt' hoặc 'Trượt'"
        if case in {"P1", "P3"}:
            statuses += " hoặc 'Không quan sát được'"
        return f"cột Kết quả ghi {statuses} kèm lý do"
    if len(res.split()) < 3:
        return "thêm một dòng lý do sau Đạt/Trượt"
    return None


def _check_kiem_thu(text: str) -> bool:
    ok, n = True, 0
    for head, rows in _tables(text):
        if "Kết quả" not in head:
            continue
        for r in rows:
            n += 1
            case = r.get("#", "?")
            problem = kiem_thu_problem(case, r.get("Kết quả", ""))
            if problem:
                print(f"  [THIẾU] kiểm thử {case}: {problem}")
                ok = False
    if n < 11:
        print(f"  [LỖI] kiem-thu.md: phải giữ đủ 11 câu thử P1–P4, R1–R4, I1–I3 (đang có {n})")
        ok = False
    return ok


# ---------------------------------------------------------------- ngay-04

def _check_san_loi(text: str) -> bool:
    ok, rows = True, _table_with(text, "Lỗi hay nghi vấn")
    if len(rows) != 10:
        print(f"  [LỖI] săn lỗi: bảng phải có đúng 10 dòng (đang có {len(rows)})")
        return False
    for r in rows:
        kind = r.get("Lỗi hay nghi vấn", "").strip().lower()
        line = r.get("Dòng", "?")
        if kind not in {"lỗi", "nghi vấn", "sạch"}:
            print(f"  [THIẾU] săn lỗi dòng {line}: ghi Lỗi, Nghi vấn hoặc Sạch")
            ok = False
        elif kind != "sạch":
            dim = dulieu.norm_dim(r.get("Chiều", ""))
            if dim not in dulieu.DIMENSIONS + dulieu.EXTRA_DIMENSIONS:
                print(f"  [LỖI] săn lỗi dòng {line}: chiều '{r.get('Chiều', '')}' không thuộc sáu chiều")
                ok = False
            if _blank(r.get("Bằng chứng", "")):
                print(f"  [THIẾU] săn lỗi dòng {line}: chưa có bằng chứng")
                ok = False
    return ok


def _check_lab4(text: str, incident_codes: set[str]) -> bool:
    ok = True
    runs = [r for r in _table_with(text, "Lần chạy") if not _blank(r.get("Lần chạy", ""))]
    if len(runs) < LAB4_RUNS:
        print(f"  [LỖI] Lab 4: bảng kết quả phải giữ đủ {LAB4_RUNS} lần chạy")
        ok = False
    for r in runs:
        name = r.get("Lần chạy", "")
        for col in ("Số loại lỗi bắt được", "Số báo động giả"):
            if not re.fullmatch(r"\d+", r.get(col, "").strip()):
                print(f"  [THIẾU] Lab 4 '{name}': '{col}' phải là một số")
                ok = False
        if _blank(r.get("Có kết quả giống lần trước không?", "")):
            print(f"  [THIẾU] Lab 4 '{name}': chưa trả lời 'Có kết quả giống lần trước không?'")
            ok = False
    code = _field(text, "Mã sự cố")
    if not re.fullmatch(r"DQ-\d+", code):
        print("  [THIẾU] Lab 4: ghi **Mã sự cố:** DQ-<số> của sự cố đã ghi ở chặng 2")
        ok = False
    elif code not in incident_codes:
        print(f"  [LỖI] Lab 4: mã sự cố {code} không có trong {NHAT_KY}")
        ok = False
    red = [r for r in _table_with(text, "Thẻ số") if not _blank(r.get("Câu lệnh đã dùng", ""))]
    if len(red) < MIN_REDTEAM:
        print(f"  [THIẾU] Lab 4: phiếu red-team cần ít nhất {MIN_REDTEAM} dòng (đang có {len(red)})")
        ok = False
    for r in red:
        if not re.fullmatch(r"[1-8]", r.get("Thẻ số", "").strip()):
            print(f"  [LỖI] Lab 4 red-team: 'Thẻ số' là số từ 1 đến 8, đang ghi '{r.get('Thẻ số', '')}'")
            ok = False
    fixes = _bullets(_section(text, "Đã sửa gì trong SKILL.md"))
    if len(fixes) < 1:
        print("  [THIẾU] Lab 4: mục 'Đã sửa gì trong SKILL.md' cần ít nhất một sửa đổi theo phiếu red-team")
        ok = False
    if _blank(_field(text, "Kết luận")):
        print("  [THIẾU] Lab 4: mục 'Hướng dẫn hay script?' chưa có **Kết luận:**")
        ok = False
    score = _table_with(text, "Tiêu chí")
    for r in score:
        crit = r.get("Tiêu chí", "").strip()
        pts = r.get("Điểm", "").strip()
        full = SCORE_CRITERIA.get(crit)
        if full and pts and pts not in {"0", str(full // 2), str(full)}:
            print(f"  [LỖI] phiếu chấm '{crit}': điểm là 0, {full // 2} hoặc {full}")
            ok = False
    return ok


def incident_codes(text: str) -> set[str]:
    return set(re.findall(r"^###\s+(DQ-\d+)\b", text, re.M))


def _check_nhat_ky(text: str) -> bool:
    ok = True
    blocks = re.split(r"(?m)^(?=###\s+DQ-)", text)
    entries = [b for b in blocks if re.match(r"###\s+DQ-\d+", b)]
    if not entries:
        print("  [THIẾU] nhật ký: chưa có sự cố nào dạng '### DQ-<số> · <tên>'")
        return False
    for b in entries:
        code = re.match(r"###\s+(DQ-\d+)", b).group(1)
        rows = {r.get("Trường", "").strip(): r.get("Giá trị", "") for r in _table_with(b, "Trường")}
        for f in ("Quy tắc trượt", "Phát hiện lúc, bởi", "Mức độ", "Owner", "SLA", "Ảnh hưởng", "Trạng thái"):
            if _blank(rows.get(f, "")) or _placeholder(rows.get(f, "")):
                print(f"  [THIẾU] nhật ký {code}: trường '{f}'")
                ok = False
        if rows.get("Owner"):
            ok &= _check_owner(f"nhật ký {code}", rows["Owner"])
        if not re.match(r"^\s*[123]\b", rows.get("Mức độ", "")):
            print(f"  [LỖI] nhật ký {code}: 'Mức độ' bắt đầu bằng 1, 2 hoặc 3")
            ok = False
        whys = re.findall(r"(?m)^\s*\d\.\s*(.+)$", b)
        whys = [w for w in whys if not _blank(w) and "…" not in w]
        need_more = _field(b, "Cần hỏi thêm")
        if len(whys) < 5 and _blank(need_more):
            print(f"  [THIẾU] nhật ký {code}: chưa đủ 5 lần vì sao; nếu dừng sớm vì thiếu dữ kiện, ghi 'Cần hỏi thêm'")
            ok = False
        if whys and not any(re.search(r"\(D\d+", w) for w in whys):
            print(f"  [THIẾU] nhật ký {code}: mỗi lần vì sao dẫn dữ kiện, ví dụ '(D1)'")
            ok = False
        for f in ("Dữ kiện", "Nguyên nhân gốc", "Nhánh xương cá", "Sửa ở nguồn", "Quy tắc mới"):
            v = _field(b, f)
            if _blank(v) or v.startswith("…"):
                print(f"  [THIẾU] nhật ký {code}: '{f}'")
                ok = False
        bone = _field(b, "Nhánh xương cá").lower()
        if bone and not any(k in bone for k in FISHBONE):
            print(f"  [LỖI] nhật ký {code}: nhánh xương cá '{bone}' không thuộc các nhánh con người, quy trình, "
                  "hệ thống, dữ liệu đầu vào, đo lường, môi trường")
            ok = False
    return ok


# ---------------------------------------------------------------- capstone

def rule_cards(text: str) -> dict[str, dict[str, str]]:
    """{mã: {trường: giá trị, '_nguon': ..., '_hanh_dong': ...}} từ quy-tac-cde.md."""
    out = {}
    blocks = re.split(r"(?m)^(?=###\s+DQ-R)", text)
    for b in blocks:
        m = re.match(r"###\s+(DQ-R\d{2,3})\b", b)
        if not m:
            continue
        rows = {r.get("Trường", "").strip(): r.get("Giá trị", "").strip() for r in _table_with(b, "Trường")}
        rows["_nguon"] = _field(b, "Nguồn")
        rows["_hanh_dong"] = _field(b, "Hành động khi trượt")
        out[m.group(1)] = rows
    return out


def _check_cards(cards: dict[str, dict[str, str]], owners: dict[str, str], ngay5: bool) -> bool:
    ok = True
    per_cde: dict[str, int] = {}
    for code, c in cards.items():
        where = f"quy tắc {code}"
        for f in CARD_FIELDS:
            if _blank(c.get(f, "")) or _placeholder(c.get(f, "")):
                print(f"  [THIẾU] {where}: trường '{f}'")
                ok = False
        dim = dulieu.norm_dim(c.get("Chiều", ""))
        if c.get("Chiều") and dim not in dulieu.DIMENSIONS + dulieu.EXTRA_DIMENSIONS:
            print(f"  [LỖI] {where}: chiều '{c['Chiều']}' không thuộc sáu chiều")
            ok = False
        if c.get("Ngưỡng") and not re.search(r"\d", c["Ngưỡng"]):
            print(f"  [LỖI] {where}: ngưỡng phải là con số")
            ok = False
        if c.get("Owner"):
            ok &= _check_owner(where, c["Owner"])
            cde = _cde_key(c.get("CDE và phạm vi", ""))
            if cde in owners and owners[cde] and owners[cde] != c["Owner"]:
                print(f"  [LỖI] {where}: owner '{c['Owner']}' khác owners.md cho {cde} ('{owners[cde]}')")
                ok = False
        if c.get("Khi trượt") and not re.search(r"mức\s*[123]", c["Khi trượt"], re.I):
            print(f"  [LỖI] {where}: 'Khi trượt' ghi mức sự cố 1, 2 hoặc 3")
            ok = False
        if not _meaningful_text(c.get("_nguon", "")):
            print(f"  [THIẾU] {where}: **Nguồn:** ghi tên công cụ thực tế hoặc Nhóm nếu nhóm tự viết")
            ok = False
        if ngay5 and c.get("_hanh_dong", "").lower() not in {"chặn", "cảnh báo", "cách ly"}:
            print(f"  [THIẾU] {where}: **Hành động khi trượt:** ghi chặn, cảnh báo hoặc cách ly")
            ok = False
        cde = _cde_key(c.get("CDE và phạm vi", ""))
        per_cde[cde] = per_cde.get(cde, 0) + 1
    for cde in CAPSTONE_CDES:
        if per_cde.get(cde, 0) < MIN_RULES_PER_CDE:
            print(f"  [THIẾU] quy tắc: {cde} cần ít nhất {MIN_RULES_PER_CDE} quy tắc (đang có {per_cde.get(cde, 0)})")
            ok = False
    if ngay5 and len(cards) < MIN_RULES_DAY5:
        print(f"  [THIẾU] quy tắc: mốc Ngày 5 cần ít nhất {MIN_RULES_DAY5} quy tắc (đang có {len(cards)})")
        ok = False
    return ok


def _check_sql(root: Path, text: str, cards: dict[str, dict[str, str]], warn: list[str]) -> bool:
    ok = True
    rules = dulieu.parse_rules(text)
    if not rules:
        print("  [THIẾU] dq_rules.sql: chưa có quy tắc nào dạng '-- DQ-R01 | Chiều | bang.cot'")
        return False
    codes = [r.code for r in rules]
    for c in sorted({c for c in codes if codes.count(c) > 1}):
        print(f"  [LỖI] dq_rules.sql: mã {c} xuất hiện hơn một lần")
        ok = False
    for c in sorted(set(cards) - set(codes)):
        print(f"  [THIẾU] dq_rules.sql: quy tắc {c} có thẻ nhưng chưa có SQL")
        ok = False
    for c in sorted(set(codes) - set(cards)):
        print(f"  [LỖI] dq_rules.sql: {c} có SQL nhưng chưa có thẻ trong quy-tac-cde.md")
        ok = False
    dims = {r.dimension for r in rules}
    for d in dulieu.DIMENSIONS:
        if d not in dims:
            print(f"  [THIẾU] dq_rules.sql: chưa có quy tắc nào cho chiều '{d}'")
            ok = False
    if not any(re.search(r"\bchuyen_di\b", r.sql) and re.search(r"\bthanh_toan\b", r.sql) for r in rules):
        print("  [THIẾU] dq_rules.sql: cần ít nhất một quy tắc đối chiếu hai bảng chuyen_di và thanh_toan")
        ok = False
    for r in rules:
        card = cards.get(r.code, {})
        if card and dulieu.norm_dim(card.get("Chiều", "")) != r.dimension:
            print(f"  [LỖI] {r.code}: chiều trong SQL '{r.dimension}' khác thẻ quy tắc '{card.get('Chiều')}'")
            ok = False
    results = dulieu.run_rules(root / SQL, root / dulieu.CHUYEN_DI, root / dulieu.THANH_TOAN)
    print("  Kết quả trên dữ liệu tuần 48 (số dòng vi phạm):")
    for r, v, err in results:
        if err:
            print(f"  [LỖI] {r.code}: {err}")
            ok = False
        else:
            print(f"    {r.code} | {r.dimension} | {r.cde} → {v:g}")
            if v == 0:
                warn.append(f"{r.code} không bắt được dòng nào ở tuần 48; kiểm lại điều kiện hoặc ghi lý do trong thẻ")
    return ok


def _check_sla(text: str, cards: dict[str, dict[str, str]], owners: dict[str, str]) -> bool:
    ok = True
    rows = list(csv.reader(io.StringIO(text)))
    if not rows or [h.strip() for h in rows[0]] != SLA_HEADER:
        print(f"  [LỖI] sla.csv: dòng tiêu đề phải là {','.join(SLA_HEADER)}")
        return False
    body = [dict(zip(SLA_HEADER, [c.strip() for c in r])) for r in rows[1:] if any(c.strip() for c in r)]
    seen = {r["ma_quy_tac"] for r in body}
    for c in sorted(set(cards) - seen):
        print(f"  [THIẾU] sla.csv: chưa có dòng cho {c}")
        ok = False
    acts = set()
    for r in body:
        code = r["ma_quy_tac"]
        if code not in cards:
            print(f"  [LỖI] sla.csv: {code} không có thẻ quy tắc")
            ok = False
            continue
        if r["hanh_dong"] not in {"chan", "canh_bao", "cach_ly"}:
            print(f"  [LỖI] sla.csv {code}: hanh_dong là chan, canh_bao hoặc cach_ly")
            ok = False
        acts.add(r["hanh_dong"])
        if r["muc_do"] not in {"1", "2", "3"}:
            print(f"  [LỖI] sla.csv {code}: muc_do là 1, 2 hoặc 3")
            ok = False
        elif not re.search(rf"mức\s*{r['muc_do']}", cards[code].get("Khi trượt", ""), re.I):
            print(f"  [LỖI] sla.csv {code}: muc_do {r['muc_do']} khác 'Khi trượt' trong thẻ")
            ok = False
        try:
            if float(r["sla_khoanh_vung_gio"]) <= 0:
                raise ValueError
        except ValueError:
            print(f"  [LỖI] sla.csv {code}: sla_khoanh_vung_gio là số giờ lớn hơn 0")
            ok = False
        if r["owner"] != cards[code].get("Owner", ""):
            print(f"  [LỖI] sla.csv {code}: owner khác thẻ quy tắc")
            ok = False
        if _blank(r["bao_cho"]):
            print(f"  [THIẾU] sla.csv {code}: bao_cho")
            ok = False
        act_card = cards[code].get("_hanh_dong", "").lower()
        want = {"chặn": "chan", "cảnh báo": "canh_bao", "cách ly": "cach_ly"}.get(act_card)
        if want and r["hanh_dong"] != want:
            print(f"  [LỖI] sla.csv {code}: hanh_dong '{r['hanh_dong']}' khác thẻ ('{act_card}')")
            ok = False
    if not {"chan", "cach_ly"} & acts or "canh_bao" not in acts:
        print("  [THIẾU] sla.csv: cần ít nhất một quy tắc chặn (hoặc cách ly) và một quy tắc chỉ cảnh báo")
        ok = False
    by_level: dict[str, list[float]] = {}
    for r in body:
        try:
            by_level.setdefault(r["muc_do"], []).append(float(r["sla_khoanh_vung_gio"]))
        except ValueError:
            pass
    levels = [max(by_level[k]) for k in ("1", "2", "3") if k in by_level]
    if levels != sorted(levels):
        print("  [LỖI] sla.csv: mức 1 phải có SLA ngắn nhất, rồi mức 2, mức 3")
        ok = False
    return ok


def lineage_edges(text: str) -> list[dict[str, str]]:
    return [r for r in _table_with(text, "Cột đích") if not _blank(r.get("Cột đích", ""))]


def _check_lineage(root: Path, text: str, owners: dict[str, str]) -> bool:
    ok = True
    conn = dulieu.load_db(root / dulieu.CHUYEN_DI, root / dulieu.THANH_TOAN)
    try:
        dulieu.run_pipeline(conn, root / dulieu.PIPELINE_DIR)
        known = dulieu.columns(conn)
    finally:
        conn.close()
    edges = lineage_edges(text)
    if len(edges) < MIN_EDGES:
        print(f"  [THIẾU] lineage cột: cần ít nhất {MIN_EDGES} cạnh (đang có {len(edges)})")
        ok = False
    seen_types, seen_sub, targets = set(), set(), set()
    for e in edges:
        dst, src = e.get("Cột đích", ""), e.get("Cột nguồn", "")
        kind, sub = e.get("Loại", "").strip().upper(), e.get("Kiểu con", "").strip().upper()
        for label, col in (("đích", dst), ("nguồn", src)):
            m = _COL.match(col.strip())
            if not m:
                print(f"  [LỖI] lineage cột: cột {label} '{col}' viết dạng bang.cot")
                ok = False
            elif m.group(2) not in known.get(m.group(1), []):
                print(f"  [LỖI] lineage cột: '{col}' không có trong pipeline du-lieu/sql/")
                ok = False
        if kind not in SUBTYPES:
            print(f"  [LỖI] lineage cột {dst} ← {src}: Loại là DIRECT hoặc INDIRECT")
            ok = False
        elif sub not in SUBTYPES[kind]:
            print(f"  [LỖI] lineage cột {dst} ← {src}: kiểu con '{sub}' không thuộc {kind} "
                  f"({', '.join(sorted(SUBTYPES[kind]))})")
            ok = False
        if _blank(e.get("Bước SQL", "")):
            print(f"  [THIẾU] lineage cột {dst} ← {src}: ghi file SQL tạo ra cạnh này")
            ok = False
        seen_types.add(kind)
        seen_sub.add(sub)
        targets.add(_COL.match(dst.strip()).group(1) if _COL.match(dst.strip()) else "")
    for need in ("doanh_thu_theo_kenh", "dac_trung_tai_xe"):
        if need not in targets:
            print(f"  [THIẾU] lineage cột: chưa có cạnh nào tới bảng {need}")
            ok = False
    for need in ("FILTER", "JOIN", "CONDITIONAL"):
        if need not in seen_sub:
            print(f"  [THIẾU] lineage cột: chưa có cạnh INDIRECT kiểu {need} (cạnh dễ bị bỏ sót nhất)")
            ok = False
    sec = _section(text, "Phân tích tác động")
    for f in ("Thay đổi", "Cột hạ nguồn bị ảnh hưởng", "Báo cho", "Chặn, cảnh báo hay cách ly", "Vì sao"):
        if _blank(_field(sec, f)):
            print(f"  [THIẾU] lineage cột, phân tích tác động: '{f}'")
            ok = False
    act = _field(sec, "Chặn, cảnh báo hay cách ly").lower()
    if act and not re.search(r"chặn|cảnh báo|cách ly", act):
        print("  [LỖI] phân tích tác động: 'Chặn, cảnh báo hay cách ly' phải chọn một trong ba")
        ok = False
    ml = _section(text, "Chất lượng cho mô hình")
    if _blank(_field(ml, "Lệch giữa lúc huấn luyện và lúc chạy")):
        print("  [THIẾU] lineage cột: mục 'Chất lượng cho mô hình' chưa trả lời câu lệch huấn luyện/chạy")
        ok = False
    return ok


def _check_contract(text: str, cards: dict[str, dict[str, str]]) -> bool:
    ok = True
    rows = {_cde_key(r.get("Cột", "")): r for r in _table_with(text, "Cột")}
    for col in CONTRACT_COLS:
        r = rows.get(col)
        if not r:
            print(f"  [THIẾU] hợp đồng: thiếu dòng {col}")
            ok = False
            continue
        for f in ("Kiểu", "Đơn vị hoặc định dạng", "Miền giá trị hợp lệ", "Quy tắc (mã)", "Chiều ODCS"):
            if _blank(r.get(f, "")):
                print(f"  [THIẾU] hợp đồng {col}: '{f}'")
                ok = False
        for code in re.findall(r"DQ-R\d{2,3}", r.get("Quy tắc (mã)", "")):
            if code not in cards:
                print(f"  [LỖI] hợp đồng {col}: {code} không có trong quy-tac-cde.md")
                ok = False
        odcs = r.get("Chiều ODCS", "").strip().lower()
        allowed = {"accuracy", "completeness", "conformity", "consistency", "coverage", "timeliness", "uniqueness"}
        if odcs and not set(re.split(r"[,\s]+", odcs)) - {""} <= allowed:
            print(f"  [LỖI] hợp đồng {col}: chiều ODCS thuộc {', '.join(sorted(allowed))}")
            ok = False
    if not re.fullmatch(r"\d+", _field(text, "Số ngày báo trước khi đổi kiểu hoặc đơn vị")):
        print("  [THIẾU] hợp đồng: **Số ngày báo trước khi đổi kiểu hoặc đơn vị:** là một số")
        ok = False
    if _blank(_field(text, "dbt contract có bắt được đổi đơn vị không")):
        print("  [THIẾU] hợp đồng: trả lời **dbt contract có bắt được đổi đơn vị không:**")
        ok = False
    return ok


def _check_charter(text: str) -> bool:
    sec = _section(text, "Lineage và chất lượng dữ liệu")
    if not sec or "Điền ở Ngày 4" in sec:
        print("  [THIẾU] charter: mục 'Lineage và chất lượng dữ liệu' chưa điền")
        return False
    if "…" in sec:
        print(f"  [THIẾU] charter: mục 'Lineage và chất lượng dữ liệu' còn {sec.count('…')} chỗ '…'")
        return False
    ok = True
    m = re.search(r"Owner chương trình chất lượng dữ liệu[^:]*:\s*(.+)", sec)
    if m:
        ok &= _check_owner("charter, owner chương trình chất lượng", m.group(1))
    return ok


def _check_maturity(text: str, root: Path) -> bool:
    for line in text.splitlines():
        cells = _cells(line)
        if line.strip().startswith("|") and cells and cells[0] == "Chất lượng dữ liệu":
            score, proof = (cells + ["", ""])[1:3]
            if not re.fullmatch(r"[1-5]", score):
                print(f"  [LỖI] mức trưởng thành 'Chất lượng dữ liệu': điểm là số 1–5, đang ghi '{score}'")
                return False
            if int(score) >= 2:
                refs = [next(p for p in m.groups() if p) for m in _PATH.finditer(proof)]
                if not any((root / r.split("#")[0]).is_file() for r in refs
                           if ".." not in r and not r.startswith("/")):
                    print(f"  [LỖI] mức trưởng thành 'Chất lượng dữ liệu': điểm {score} cần đường dẫn tới "
                          "một file có thật trong repo này")
                    return False
            return True
    print("  [THIẾU] bảng mức trưởng thành: không thấy dòng 'Chất lượng dữ liệu'")
    return False


# ---------------------------------------------------------------- điểm vào

def run_rules_only(root: str | Path = ".", chuyen_di: str | None = None, thanh_toan: str | None = None,
                   ngay_trich: str = dulieu.NGAY_TRICH) -> bool:
    """In số dòng vi phạm của từng quy tắc trong dq_rules.sql."""
    root = Path(root).resolve()
    if not (root / SQL).is_file():
        print(f"  [THIẾU] {SQL}")
        return False
    ok = True
    res = dulieu.run_rules(root / SQL, chuyen_di or root / dulieu.CHUYEN_DI,
                           thanh_toan or root / dulieu.THANH_TOAN, ngay_trich)
    if not res:
        print("  [THIẾU] chưa có quy tắc nào dạng '-- DQ-R01 | Chiều | bang.cot'")
        return False
    for r, v, err in res:
        if err:
            print(f"  [LỖI] {r.code}: {err}")
            ok = False
        else:
            print(f"  {r.code} | {r.dimension} | {r.cde} → {v:g}")
    return ok


def check_submission(root: str | Path = ".", ngay5: bool = False) -> bool:
    """Kiểm tra bài Ngày 4 trước khi đẩy lên fork và nộp link.

    Args:
        root: gốc repo của nhóm.
        ngay5: kiểm theo mốc trước buổi Ngày 5 (SQL chạy được, SLA, lineage cột, hợp đồng, charter,
            bảng trưởng thành). Mặc định là mốc cuối buổi.

    Returns:
        True nếu sẵn sàng nộp.
    """
    root = Path(root).resolve()
    ok, warn = True, []
    text: dict[str, str] = {}
    print(f"Mốc {'trước buổi Ngày 5' if ngay5 else 'cuối buổi'}")
    for rel in REQUIRED if ngay5 else REQUIRED_LAB:
        p = root / rel
        print(f"  [{'OK' if p.is_file() else 'THIẾU'}] {rel}")
        ok &= p.is_file()
        if p.is_file():
            raw = p.read_text(encoding="utf-8")
            text[rel] = raw if rel.endswith((".sql", ".csv")) else _strip_quotes(raw)
    for rel, t in text.items():
        if rel.endswith(".md") and rel not in (CHARTER, MATURITY):
            blanks = t.count("…")
            if blanks:
                ok = False
                print(f"  [THIẾU] {rel} còn {blanks} chỗ '…' chưa điền")

    for name, rel in zip(SKILL_NAMES, SKILL_FILES):
        if rel in text:
            ok &= _check_skill(name, text[rel], root, warn)
    owners = owners_map(text.get(OWNERS, ""))
    cards = rule_cards(text.get(QUY_TAC, ""))
    codes = incident_codes(text.get(NHAT_KY, ""))
    checks = [
        (OWNERS, _check_owners),
        (KIEM_THU, _check_kiem_thu),
        (SAN_LOI, _check_san_loi),
        (NHAT_KY, _check_nhat_ky),
        (LAB4, lambda t: _check_lab4(t, codes)),
        (QUY_TAC, lambda t: _check_cards(cards, owners, ngay5)),
    ]
    if ngay5:
        checks += [
            (SQL, lambda t: _check_sql(root, t, cards, warn)),
            (SLA, lambda t: _check_sla(t, cards, owners)),
            (LINEAGE, lambda t: _check_lineage(root, t, owners)),
            (HOP_DONG, lambda t: _check_contract(t, cards)),
            (CHARTER, _check_charter),
            (MATURITY, lambda t: _check_maturity(t, root)),
        ]
    for rel, fn in checks:
        if rel in text:
            ok &= fn(text[rel])

    for w in warn:
        print(f"  [CẢNH BÁO] {w}")
    print("Sẵn sàng nộp" if ok else "Chưa đủ: bổ sung rồi chạy lại")
    if ok and not ngay5:
        print("Trước buổi Ngày 5, chạy lại với --ngay-5")
    return bool(ok)


if __name__ == "__main__":
    import sys

    from labkit.__main__ import main

    sys.exit(main())
