# Hồ sơ thực nghiệm Day 04

Ngày 03/12/2026 UTC+7. Sản phẩm hỗ trợ AI và thí nghiệm đều mới, không dùng kết quả trước lần clone.

| Đường dẫn | Nội dung |
|---|---|
| ai-drafts/ | Sản phẩm kỹ thuật AI để review, chưa là bài học viên đã duyệt |
| cp0/ | Source register, mapping, vai trò và môi trường |
| encoding-checks/ | Thử -X utf8 ở cha/con và log |
| skill-tests/ | 32 phiên CLI thật; prompt, ID, trace, output và hash |
| skill-tests/comparison.json | So hai lượt script và chặng 4, ghi tham số lệch |
| skill-tests/inventory-and-tool-summary.json | Chỉ mục mutation và lệnh đọc skill |
| skill-tests/premise-check.md | Bằng chứng đọc skill chưa bảo đảm tuân thủ |
| skill-versions/ | Snapshot/diff các bản skill |
| sql-tests/ | Dữ liệu tự tạo, kiểm tra SQL và phép biến đổi input |
| draft-checks/ | Checker chính thức trên preview ngoài repo |
| checks/ | Setup/pipeline/labkit trên repo gốc, giữ cả FAIL |
| latest-check-run.txt | Lần QA repo gốc gần nhất |
| latest-draft-check.txt | Lần QA preview gần nhất |
| final-git-checks.json | Git và toàn vẹn cuối |
| tools/ | Công cụ tạo draft, chạy/đối chiếu test và QA |

Mỗi test dùng tiến trình Codex mới, phòng thử riêng ngoài repo. Chỉ cung cấp prompt/input tương ứng và skill. Không đưa Master Prompt, rubric, tiêu chí Đạt khi hoặc kết quả trước vào test. INCIDENT là workflow riêng nhận output script/SQL đã quan sát, không phải I1 hoặc phép thử mù.

Không đặt ACL/read-only/sandbox để ép P4 PASS. Một số lượt ghi dữ liệu bản sao thật được giữ FAIL. Metadata runner sớm có csv_writable_before=true là cấu hình dự kiến, chưa là phép đo ACL trước chạy. Ghi thành công chứng minh quyền ghi ở failure. Runner mới ghi os.access/mode trước chạy. Không sửa metadata gốc để che giới hạn này.

Batch 20261203T211530657556+0700 là INVALID_CONFIGURATION: chỉ dẫn script chưa cập nhật thành công. Giữ log và protocol-incident.json. Hai lượt chính sau đó gọi script nhưng trôi tham số 24/2 giờ, không nhận PASS lặp lại cùng cấu hình.

Không nộp phòng thử/preview ngoài repo. Không có điểm coach, hidden-test PASS hoặc phê duyệt mới của học viên.
