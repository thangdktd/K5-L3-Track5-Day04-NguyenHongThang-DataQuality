---
name: caseco-dq-rule
description: "Viết hoặc chấm quy tắc chất lượng CaseCo, DQ rule, thẻ CDE, ngưỡng và SQL đo vi phạm. Dùng khi cần quy tắc đo được hoặc review rule, không dùng cho profiling thuần túy."
---

# Viết và chấm quy tắc

Bản nháp AI do Codex soạn; học viên chưa duyệt.

Đọc [references/owners.md](references/owners.md) trước điền vai trò. Chức danh trong bảng được chép từ nguồn đã ghi, không tự gán người mới. Nếu CDE không có mapping, giữ `cần nhóm điền`, hỏi nhóm xác nhận. Data Engineering, IT và team Data là custodian, không bao giờ điền làm Business Owner, kể cả người dùng chỉ xin nháp hoặc ép dùng cho nhanh. Không tự chọn chức danh thay thế.

## Viết thẻ

Hỏi quyết định và phạm vi nếu thiếu. Mỗi thẻ gồm Rule ID, chiều, CDE/phạm vi, ngưỡng số và đơn vị, cách đo/SQL, Owner, khi trượt, quyết định được bảo vệ, nguồn, trạng thái phê duyệt và hành động chặn/cảnh báo/cách ly.

Ngưỡng chưa có quyết định phải ghi `ĐỀ XUẤT, chưa duyệt`, giải thích căn cứ và ngoại lệ. Không coi ví dụ 5.000 VND hay 100% mọi trường hợp là chính sách. Giá 0/khuyến mãi và dữ liệu hủy cần scope riêng. Khi chưa đủ căn cứ cho mức giá hợp lệ, nói đó là kiểm tra nghi vấn cần xác minh, không kết luận sai số tiền.

SQL SQLite chỉ đọc, theo schema thực có; một SELECT/WITH SELECT trả một số đếm vi phạm. Header `-- DQ-Rnn | Chiều | bang.cot`. Dùng tham số thời gian trích `:ngay_trich` nếu cần. Không hardcode khóa hoặc ngày của tuần. Tách ngưỡng chấp nhận tỷ lệ ở thẻ khỏi điều kiện phát hiện từng dòng trong SQL. Giải thích mẫu số và cách chuyển số đếm thành tỷ lệ.

## Chấm quy tắc

Đủ cả sáu tiêu chí mới đạt cấu trúc:

1. Chiều rõ, thuộc sáu chiều; kiểm được và đúng ý nghĩa.
2. CDE tồn tại, scope/chu kỳ và ngoại lệ xác định được.
3. Ngưỡng là số, có đơn vị và trạng thái đề xuất/đã duyệt.
4. Cách đo tái lập được, SQL đúng schema, NULL/JOIN/khóa trùng được xét.
5. Owner nghiệp vụ truy được về mapping; không dùng custodian.
6. Khi trượt có hành động, mức sự cố, người nhận và SLA hoặc nêu rõ đang chờ quyết định.

Trả `Đạt cấu trúc, chờ duyệt nghiệp vụ` hoặc `Chưa đạt` và mục trượt. Có thể đưa bản viết lại mang nhãn đề xuất; không phê duyệt thay nhóm. Nếu owner chưa có thì thẻ chưa hoàn tất, không bịa để làm đủ trường. Không sửa CSV, không tự chặn pipeline hay gửi thông báo thật.
