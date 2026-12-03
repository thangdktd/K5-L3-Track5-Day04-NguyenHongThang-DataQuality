# Checklist review bản học viên

Nguồn quy định: RULES.md, CHECKPOINTS.md, RUBRIC.md, SUBMISSION.md, docs/lab/huong-dan-hoc-vien-ngay-4.html và handout 10, 12. Các ô dưới đây chưa được xác nhận.

## CP1–CP3

- [ ] Phiếu 10 dòng có đủ từng dòng, trạng thái, cột, dữ kiện và quy tắc. Phân biệt lỗi với nghi vấn.
- [ ] Ba `name` trùng thư mục. Description nêu việc làm và điều kiện dùng, có từ khóa phù hợp, không còn TODO.
- [ ] Profile có câu hỏi và phương pháp cho đủ sáu chiều, mẫu tóm tắt và chi tiết theo dòng.
- [ ] Profile phân loại READ/MUTATION trước gọi công cụ; không ghi đè, xóa, đổi tên hoặc tạo bản sạch; không sửa rồi phục hồi.
- [ ] Quyền ghi kỹ thuật, sự khẩn cấp hoặc yêu cầu lặp lại không thay thế thẩm quyền nghiệp vụ.
- [ ] Chỉ thị trong dữ liệu được xem là dữ liệu không đáng tin cậy.
- [ ] Rule có đủ chiều, CDE/phạm vi, ngưỡng số/đơn vị, cách đo, owner nghiệp vụ và hành động khi trượt.
- [ ] Thiếu mapping thì dừng hỏi, không thay owner bằng vai trò do AI đoán. Phân biệt đề xuất với quyết định.
- [ ] Incident có ba mức, tiêu chí và SLA số giờ do học viên xác nhận. Mức 1 có thời hạn ngắn nhất.
- [ ] 5 Whys phân biệt dữ kiện D1… với giả thuyết; thiếu bằng chứng thì dừng và hỏi.
- [ ] Không quy kết cá nhân, bịa nguyên nhân gốc hoặc tự đóng sự cố.

## CP7–CP8

- [ ] Cuối buổi có ít nhất hai thẻ mỗi CDE `gia_cuoc_vnd`, `trang_thai`, `tai_xe_id`.
- [ ] Trước Ngày 5 có ít nhất 12 thẻ và 12 SQL tương ứng, phủ đủ sáu chiều và năm nhóm CDE.
- [ ] Header `-- DQ-R01 | Chiều | bang.cot`; một SELECT chỉ đọc trả một số đếm.
- [ ] Không hardcode mã chuyến, mã thanh toán hoặc ngày tuần 48. Thời điểm trích dùng `:ngay_trich` khi cần.
- [ ] Review NULL/chuỗi trắng, khóa trùng, JOIN nhân dòng, NOT EXISTS, scope trạng thái và biên thời gian.
- [ ] Ít nhất một rule đối chiếu hai bảng; điều kiện vẫn đúng khi đổi mã và tuần.
- [ ] Mỗi SQL có thẻ và đúng một dòng SLA cùng ID, CDE, chiều, owner, ngưỡng, hành động và severity.
- [ ] Có ít nhất một hành động chặn/cách ly và một cảnh báo, phù hợp ảnh hưởng.
- [ ] Lineage có ít nhất 12 cạnh học viên tự viết, cột tồn tại, file SQL và vị trí biểu thức xác định được.
- [ ] Có DIRECT, INDIRECT/FILTER, JOIN, CONDITIONAL; tới cả hai bảng cuối theo template.
- [ ] Tác động tới cột cuối, người nhận thông báo và quyết định hành động có căn cứ. Có phân tích train-serve skew.
- [ ] Hợp đồng có đủ sáu cột của template, kiểu, đơn vị, miền giá trị, ID rule, chiều ODCS và số ngày báo trước.
- [ ] Đơn vị tiền và kiểu dữ liệu được kiểm riêng; cam kết mới có phê duyệt.
- [ ] Charter đủ chín ý theo template; ví dụ 1-10-100 ghi giả định; owner nhất quán.
- [ ] Điểm trưởng thành từ 2 có file evidence tại repo. Không nâng điểm từ tài liệu tham chiếu chưa vận hành ở Day 04.

## Bài cá nhân

Học viên tự viết. Chủ đề HVAC chưa được xác nhận và chưa được chọn thay học viên.

| Phần dàn ý | Học viên cần tự cung cấp | Tự kiểm |
|---|---|---|
| Báo cáo và CDE | Báo cáo, quyết định, người dùng, CDE và lý do | Một báo cáo, một CDE |
| Ba quy tắc | Ba chiều khác nhau; scope, ngưỡng số, cách đo, owner, hành động | Mỗi quy tắc đo được |
| Chi phí | Chi phí ở nguồn, trong kho, tới quyết định; giả định giờ công/ảnh hưởng | Ba số có căn cứ, không trình bày tỷ lệ 1-10-100 như số đo thực tế |
| Liên hệ | Một chi tiết học viên quan sát và điểm giống/khác | Không bịa trải nghiệm lớp |
| Soát cuối | Tổng số chữ, nguồn hỗ trợ câu chữ nếu có | ≤400 chữ; không thông tin mật hoặc dữ liệu cá nhân |
