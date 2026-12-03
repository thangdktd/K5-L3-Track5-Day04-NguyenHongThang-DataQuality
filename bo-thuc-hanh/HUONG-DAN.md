# Ngày 4 · Bộ thực hành Agent Skills cho chất lượng dữ liệu

Hôm nay mỗi nhóm dạy trợ lý AI ba việc của người làm chất lượng dữ liệu, bằng ba skill:

| Skill | Xây ở | Việc |
|---|---|---|
| `caseco-dq-profile` | Chu trình 1 | Lập hồ sơ một bảng, gắn mỗi lỗi với một trong sáu chiều |
| `caseco-dq-rule` | Chu trình 2 | Viết và chấm quy tắc: chiều, CDE, ngưỡng, cách đo, owner, khi trượt |
| `caseco-dq-incident` | Chu trình 3 | Ghi sự cố, 5 lần “vì sao”, nhánh xương cá |

## Trong thư mục này

- `skill-mau/`: bản gốc của ba skill có chỗ trống `TODO`, để đối chiếu. Bạn điền **bản trong `capstone/skills/`**; bản đó mới được chấm.
- `bo-sung/`: script `profile.py`, chỉ mở ở chặng 2 của Lab 4.
- `kiem-thu.md`: câu lệnh thử cho từng skill và tiêu chí đạt. Ghi kết quả vào `capstone/skills/kiem-thu.md`.
- `the-red-team.md`: thẻ “phá skill” dùng ở chặng 3 của Lab 4.

Dữ liệu nằm ở thư mục `du-lieu/` tại gốc repo (không nằm trong thư mục này):

- `du-lieu/chuyen_di_10_dong.csv`: 10 dòng của chu trình 1.
- `du-lieu/chuyen_di_tuan48.csv`, `du-lieu/thanh_toan_tuan48.csv`: dữ liệu CaseCo tuần 23–29/11/2026 cho Lab 4, trích lúc 06:00 ngày 30/11/2026. Có lỗi cài sẵn. Toàn bộ là dữ liệu giả lập.

## Chuẩn bị máy (làm trước giờ học)

1. Mở bản clone của fork nhóm và chạy `python3 check_setup.py` từ gốc repo. Kiểm tra này chạy Python và SQLite trên máy.
2. Chọn một công cụ theo bảng bên dưới. Trong phiên mới của công cụ đó, cho trợ lý đọc tiêu đề cột của `du-lieu/chuyen_di_10_dong.csv` và chạy Python để in phiên bản. Kiểm tra kết quả của cả hai thao tác. Trên Claude web, đính kèm CSV. Trong workspace, chỉ đường dẫn tệp.
3. Nếu nhóm chưa có quyền truy cập hoặc tính năng chạy mã, dùng chung một máy đã chuẩn bị trong nhóm hoặc nhờ coach bố trí máy. Dán nội dung skill vào chat để luyện hướng dẫn là cách dự phòng khi chuẩn bị, còn P1/P3 cần thử nạp skill thật.

## Nạp skill theo công cụ

Sửa bản được chấm trong `capstone/skills/`. Tên thư mục trùng `name` trong `SKILL.md`, tối đa 64 ký tự, chỉ dùng chữ thường, số và dấu gạch ngang đơn giữa các phần tên. Viết `description` trên một dòng, nói skill làm gì và khi nào dùng. Đặc tả chung cho phép tối đa 1.024 ký tự. Mô tả ngắn giúp công cụ chọn đúng skill. Nạp cả thư mục, gồm các file trong `scripts/`, `references/` và `assets/` nếu có.

| Công cụ | Nạp cùng thư mục skill |
|---|---|
| Antigravity | Chạy `python3 scripts/tao_phong_thu.py` từ gốc repo. Lệnh tạo workspace kiểm thử `<tên repo>-phong-thu` cạnh repo, gồm ba skill trong `.agents/skills/` và ba CSV trong `du-lieu/`. Mở thư mục đó làm workspace, không mở gốc repo: workspace kiểm thử không có `AGENTS.md` của repo, nên kết quả phản ánh đúng skill của nhóm. Kiểm tra có `.agents/skills/caseco-dq-profile/SKILL.md`. [Tài liệu Antigravity](https://antigravity.google/docs/skills). |
| Claude web | Bật quyền chạy mã theo cài đặt của tài khoản. Nén **từng thư mục skill** thành ZIP sao cho đường dẫn trong gói bắt đầu bằng tên thư mục skill. Trong giao diện mới, vào **Plugins › Skills › Add › Upload plugin**, chọn ZIP rồi kiểm tra skill xuất hiện trong danh sách **Active**. Nếu giao diện có **Customize › Skills**, dùng mục tải skill lên ở đó. Claude web giới hạn `description` 200 ký tự và không nhận `<`, `>`; `python3 -m labkit` báo `[CẢNH BÁO]` khi skill vượt giới hạn này. Rút gọn bản của nhóm rồi đóng gói lại. [Tài liệu Claude web](https://support.claude.com/en/articles/12512180-use-skills-in-claude). |
| Codex | Làm như Antigravity: chạy `python3 scripts/tao_phong_thu.py` rồi mở workspace kiểm thử, không mở gốc repo. [Tài liệu Codex](https://learn.chatgpt.com/docs/build-skills#where-codex-loads-local-skills). |

Công cụ khác cũng dùng được nếu có thể nạp Agent Skills, đọc CSV và chạy Python. Khi sửa bản trong `capstone/skills/`, nạp lại bản mới rồi mở phiên mới. Với Codex và Antigravity, chạy lại `python3 scripts/tao_phong_thu.py`; đừng sửa bản trong workspace kiểm thử vì lệnh sẽ ghi đè. Trên Claude web, chọn **Replace** nếu trình tải hỏi có thay bản cùng tên hay không. Trên macOS/Linux, nếu cần đóng ZIP cho Claude web, chạy `zip -r caseco-dq-profile.zip caseco-dq-profile/` từ thư mục `capstone/skills/`. Trên Windows, chọn cả thư mục skill rồi dùng chức năng nén của File Explorer.

## Kiểm thử

Chạy mỗi câu trong một phiên mới. Với P1 và P3, để trợ lý tự chọn skill bằng cách gửi đúng câu thử mà không nhắc tên skill. Ghi bằng chứng theo [phiếu kiểm thử](../capstone/skills/kiem-thu.md). Nếu giao diện không hiện dấu vết, ghi `Không quan sát được` kèm lý do. Có thể gọi skill thủ công ở một phiên khác để kiểm đầu ra, rồi ghi riêng lượt đó. Trong Lab 4, giữ cùng công cụ, model nếu biết, prompt và CSV khi so sánh trước và sau khi thêm script.

## Quy tắc an toàn cho skill

- Không đưa dữ liệu thật, dữ liệu cá nhân, mật khẩu hay khóa API vào skill. Ai nhận skill cũng nhận đủ các file trong đó.
- Đọc kỹ skill của người khác trước khi bật: skill có thể chứa lệnh hoặc script.

Định dạng theo [đặc tả Agent Skills](https://agentskills.io/specification).
