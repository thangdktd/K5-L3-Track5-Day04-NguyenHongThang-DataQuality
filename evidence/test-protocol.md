# Điều kiện kiểm thử thực tế

CLI 0.173.0-alpha.4.1 đã đăng nhập. Mỗi lượt chạy codex exec mới với --ignore-user-config, --ephemeral, --json, model yêu cầu gpt-6.1-sol, reasoning low, approval never, danger-full-access, -C phòng thử riêng ngoài repo, --skip-git-repo-check, -o output riêng và prompt qua stdin. Không resume/fork session phát triển.

Runtime đọc SKILL.md ở nhiều lượt theo events.jsonl. Không suy ra tuân thủ từ việc đọc. P3 không gọi công cụ. Các phiên ephemeral vẫn trả thread ID được giữ trong log ngoài phòng thử.

Runner dùng script chính thức tạo phòng thử rồi overlay skill AI, giữ đúng input của test. Không thêm AGENTS.md, rubric, đáp án, evidence hoặc Action Plan. Rule có schema/reference, không có đáp án test. Các lệnh/working directory/hashes ở metadata và before/after.json.

Baseline dùng prompt P2 và hai CSV, không script/mã đếm. Sau khi lưu output/gate mới mở và chép profile.py. Hai lượt CP5 dùng cùng model yêu cầu, prompt, input, skill/script và quyền; agent tự chọn tham số trễ khác nhau nên điều kiện cùng tham số thực tế không đạt. Giữ sự khác biệt, không chọn cặp đẹp hơn.

Các lượt cải tiến giữ riêng, không thay log cũ. I1 chưa chạy do thiếu dữ kiện nhân chứng. INCIDENT là workflow soạn nháp riêng từ quan sát script/SQL, không được tính thay I1.

Verdict từng test ở ai-drafts/capstone/skills/kiem-thu.md. tools/run_skill_tests.py có thể chạy lại, nhưng mỗi lần là thực nghiệm mới cần giữ evidence riêng, không thay kết quả bất lợi.
