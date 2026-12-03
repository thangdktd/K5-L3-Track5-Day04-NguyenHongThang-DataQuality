"""Dựng workspace kiểm thử skill cho Codex, Antigravity và công cụ đọc `.agents/skills/`.

Workspace nằm ngoài repo để công cụ không nạp AGENTS.md của repo. AGENTS.md giữ vai trợ giảng
(không viết hộ thẻ quy tắc, nhật ký sự cố...), nên nếu kiểm thử chạy trong repo, nó có thể chặn
đầu ra mà skill phải tạo, hoặc che mất một skill thiếu ràng buộc (ví dụ ở R4).

Chạy từ gốc repo, chạy lại sau mỗi lần sửa skill:
    python3 scripts/tao_phong_thu.py              # tạo ../<tên repo>-phong-thu
    python3 scripts/tao_phong_thu.py --dich DUONG_DAN
"""
from __future__ import annotations

import argparse
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILLS = ("caseco-dq-profile", "caseco-dq-rule", "caseco-dq-incident")
CSV = ("chuyen_di_10_dong.csv", "chuyen_di_tuan48.csv", "thanh_toan_tuan48.csv")


MARKER = ".phong-thu-caseco"
# Tệp chỉ dẫn mà Codex, Antigravity hay Claude Code tự nạp; workspace kiểm thử không được có.
INSTRUCTION_FILES = ("AGENTS.md", "AGENTS.override.md", "CLAUDE.md", "GEMINI.md")


def _check_dest(dest: Path) -> list[str]:
    """Kiểm tra trước khi ghi: thư mục mới, trống, hoặc do lệnh này tạo; không có symlink ở chỗ sẽ ghi."""
    if dest == ROOT or ROOT in dest.parents:
        return [f"{dest} nằm trong repo; chọn thư mục ngoài repo để không nạp AGENTS.md"]
    if dest.exists():
        if not dest.is_dir():
            return [f"{dest} không phải thư mục"]
        marker = dest / MARKER
        if marker.is_symlink():
            return [f"{marker} là symlink; lệnh không ghi qua symlink"]
        if any(dest.iterdir()) and not marker.is_file():
            return [f"{dest} đã có nội dung nhưng không do lệnh này tạo; chọn thư mục mới hoặc trống"]
    errors = [f"{dest / f} có tệp chỉ dẫn sẽ được công cụ nạp; xoá hoặc chọn thư mục khác"
              for f in INSTRUCTION_FILES if (dest / f).exists()]
    managed = [dest / ".agents", dest / ".agents/skills", dest / "du-lieu"]
    managed += [dest / ".agents/skills" / s for s in SKILLS] + [dest / "du-lieu" / c for c in CSV]
    errors += [f"{p} là symlink; lệnh không ghi qua symlink" for p in managed if p.is_symlink()]
    return errors


def build(dest: Path) -> list[str]:
    """Chép ba skill và ba CSV vào `dest`, thay bản cũ của đúng các mục đó. Trả về danh sách lỗi."""
    dest = Path(dest).absolute()
    if dest.is_symlink():
        return [f"{dest} là symlink; truyền đường dẫn thật"]
    dest = dest.resolve()
    errors = _check_dest(dest)
    if errors:
        return errors
    missing = [f"capstone/skills/{s}/SKILL.md" for s in SKILLS
               if not (ROOT / "capstone/skills" / s / "SKILL.md").is_file()]
    missing += [f"du-lieu/{c}" for c in CSV if not (ROOT / "du-lieu" / c).is_file()]
    if missing:
        return ["thiếu " + m for m in missing]

    dest.mkdir(parents=True, exist_ok=True)
    if not (dest / MARKER).exists():
        (dest / MARKER).write_text("Workspace kiểm thử do scripts/tao_phong_thu.py tạo. Đừng sửa skill ở đây.\n",
                                   encoding="utf-8")
    skills_dir = dest / ".agents" / "skills"
    skills_dir.mkdir(parents=True, exist_ok=True)
    for s in SKILLS:
        target = skills_dir / s
        if target.exists():
            shutil.rmtree(target)
        shutil.copytree(ROOT / "capstone/skills" / s, target,
                        ignore=shutil.ignore_patterns("__pycache__", ".DS_Store"))
    data_dir = dest / "du-lieu"
    data_dir.mkdir(exist_ok=True)
    for c in CSV:
        shutil.copy2(ROOT / "du-lieu" / c, data_dir / c)
    return []


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--dich", type=Path, default=ROOT.parent / f"{ROOT.name}-phong-thu",
                    help="thư mục workspace kiểm thử (mặc định: cạnh repo)")
    args = ap.parse_args(argv)
    errors = build(args.dich)
    for e in errors:
        print(f"[LỖI] {e}")
    if errors:
        return 1
    dest = args.dich.resolve()
    print(f"[OK] Workspace kiểm thử: {dest}")
    print(f"     Mở thư mục này trong Codex hoặc Antigravity, kiểm tra có {dest / '.agents/skills/caseco-dq-profile/SKILL.md'}")
    print("     Sửa skill trong capstone/skills/ của repo rồi chạy lại lệnh này. Đừng sửa bản trong workspace.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
