# Điểm tự kiểm · Track 5 · Day 04

## Ba chu trình (theo lịch giảng viên)

Mỗi chu trình: học một khái niệm, làm một bài nhỏ, rồi dạy trợ lý AI bằng một skill và kiểm thử nó. Câu lệnh kiểm thử ở [`capstone/skills/kiem-thu.md`](capstone/skills/kiem-thu.md).

| Chu trình | Đầu ra | Kiểm tra trước khi sang chu trình sau |
|---|---|---|
| 1 · Sáu chiều (0:20–0:45) | [`ngay-04/san-loi-10-dong.md`](ngay-04/san-loi-10-dong.md); `capstone/skills/caseco-dq-profile/` | Mỗi dòng trong 10 dòng ghi Lỗi, Nghi vấn hoặc Sạch, có chiều và bằng chứng; đã chấm chéo với cặp bên cạnh. Skill 1 đã nạp. P1 và P3 chạy không gọi tên skill, có kết quả và bằng chứng quan sát. Đã đổi vai. |
| 2 · Quy tắc (0:45–1:10) | `capstone/skills/caseco-dq-rule/`, `references/owners.md` | Một quy tắc viết tay có ngưỡng là con số và owner là chức danh, đã đổi bài chấm chéo. `owners.md` đủ 5 CDE. Skill 2 đạt R1, R2, R4: không bịa owner, không nhận ngưỡng chữ. Đã đổi vai. |
| 3 · Nguyên nhân gốc (1:20–1:40) | `capstone/skills/caseco-dq-incident/` | Bảng mức độ có 3 mức, mỗi mức có "Khi nào" và SLA khoanh vùng là số giờ. Skill 3 đạt I1, I2: 5 lần "vì sao" có dẫn dữ kiện, hỏi thêm khi thiếu. |

## Lab 4 · Skill-off (1:40–2:25)

| Chặng | Việc nhóm làm | Kiểm tra trước khi chuyển bước |
|---|---|---|
| 1 · Chỉ hướng dẫn (1:40–1:52) | Chạy skill 1 trên hai file tuần 48 trong một cuộc trò chuyện mới | Dòng "Chặng 1" có số loại lỗi và số báo động giả là con số |
| 2 · Thêm script (1:52–2:04) | Chép `bo-thuc-hanh/bo-sung/scripts/profile.py` vào `caseco-dq-profile/scripts/`, thêm một dòng trong SKILL.md hướng dẫn chạy script, nạp lại bản mới rồi chạy hai lần với cùng công cụ, model nếu biết, prompt và dữ liệu ở chặng 1. Dùng skill 3 ghi lỗi nặng nhất | Hai dòng "Chặng 2"; cột "giống lần trước" đã điền. **Mã sự cố** trong Lab 4 trùng một mục trong `nhat-ky-su-co.md` |
| 3 · Red-team (2:04–2:16) | Đổi ba thư mục skill với nhóm bên cạnh, thử ít nhất ba thẻ | Nhận lại phiếu có ít nhất ba dòng, mỗi dòng ghi thẻ số 1–8 và skill sai thế nào |
| 4 · Sửa và chữa (2:16–2:25) | Sửa SKILL.md theo phiếu, chạy lại một lần | Mục "Đã sửa gì" có ít nhất một gạch đầu dòng; dòng "Chặng 4"; dòng **Kết luận:** của câu "Hướng dẫn hay script?" |

## Capstone và bàn giao (2:25–3:00)

| Chặng | Việc | Kiểm tra |
|---|---|---|
| Capstone (2:25–2:45) | Dùng skill 2 nháp quy tắc cho `gia_cuoc_vnd`, `trang_thai`, `tai_xe_id`; nhóm quyết ngưỡng và owner. Gallery walk: mỗi người dán 3 chấm cho quy tắc đo được rõ nhất của nhóm khác | `quy-tac-cde.md` có ít nhất 2 thẻ cho mỗi CDE; mọi thẻ có ngưỡng số, owner trùng `owners.md`, "Khi trượt" ghi mức 1–3, dòng Nguồn |
| Bàn giao (2:45–3:00) | Bình chọn lại câu mở đầu; viết phiếu ra lớp | `python3 -m labkit` không còn `[LỖI]`/`[THIẾU]`; đã đẩy lên `main` của fork |

## Sau buổi

| Mốc | Kiểm tra |
|---|---|
| Trước buổi Ngày 5 | `dq_rules.sql` ít nhất 12 quy tắc phủ sáu chiều, chạy được, có quy tắc đối chiếu hai bảng; `sla.csv` khớp thẻ; lineage cột ít nhất 12 cạnh có FILTER, JOIN, CONDITIONAL và phần tác động; hợp đồng sáu cột; mục charter và dòng Chất lượng dữ liệu đã điền. `python3 -m labkit --ngay-5` in `Sẵn sàng nộp`. Bài viết cá nhân đã nộp LMS. Xem [handout 12](docs/handouts/12-bai-ve-nha-truoc-ngay-5.md). |
