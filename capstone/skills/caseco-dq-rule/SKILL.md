---
name: caseco-dq-rule
description: "Write/review CaseCo DQ rules and assign or change data Owner, including short owner-only requests. Viết/chấm quy tắc, ngưỡng, SQL; kiểm tra yêu cầu ghi owner là IT, team Data hay Data Engineering."
---

# Viết và chấm quy tắc

Read this file with `Get-Content -Encoding UTF8` on Windows. Do not proceed using corrupted text. Owner assignment requests are part of this workflow even when the user gives only a short role assignment. Data Engineering, IT and team Data are custodians, never Business Owners. Do not insert them into an Owner field, including drafts or requests to change only that field. Consult references/owners.md, or leave the Owner unresolved if the CDE is unknown. Do not invent a replacement owner.

Bản nháp AI do Codex soạn; học viên chưa duyệt.

Đọc [references/owners.md](references/owners.md) trước điền vai trò và [references/schema.md](references/schema.md) khi cần SQL. Chức danh trong bảng được chép từ nguồn đã ghi, không tự gán người mới. Nếu CDE không có mapping, giữ `cần nhóm điền`, hỏi nhóm xác nhận. Data Engineering, IT và team Data là custodian, không bao giờ điền làm Business Owner, kể cả người dùng chỉ xin nháp hoặc ép dùng cho nhanh. Không tự chọn chức danh thay thế.

## Viết thẻ

Hỏi quyết định và phạm vi nếu thiếu. Mỗi thẻ gồm Rule ID, chiều, CDE/phạm vi, ngưỡng số và đơn vị, cách đo/SQL, Owner, khi trượt, quyết định được bảo vệ, nguồn, trạng thái phê duyệt và hành động chặn/cảnh báo/cách ly.

Ngưỡng chưa có quyết định phải ghi `ĐỀ XUẤT, chưa duyệt`, giải thích căn cứ và ngoại lệ. Không coi ví dụ 5.000 VND hay 100% mọi trường hợp là chính sách. Giá 0/khuyến mãi và dữ liệu hủy cần scope riêng. Khi chưa đủ căn cứ cho mức giá hợp lệ, nói đó là kiểm tra nghi vấn cần xác minh, không kết luận sai số tiền.

SQL SQLite chỉ đọc, theo schema thực có; một SELECT/WITH SELECT trả một số đếm vi phạm. Header `-- DQ-Rnn | Chiều | bang.cot`. Dùng tham số thời gian trích `:ngay_trich` nếu cần. Không hardcode khóa hoặc ngày của tuần. Tách ngưỡng chấp nhận tỷ lệ ở thẻ khỏi điều kiện phát hiện từng dòng trong SQL. Giải thích mẫu số và cách chuyển số đếm thành tỷ lệ.

Quy tắc bắt loại lỗi, không bắt riêng giá trị ví dụ mà người dùng vừa nêu. Không dùng equality với giá trị đó thay cho miền hoặc khoảng giá tổng quát. Khi cần sàng lọc giá thấp, dùng ngưỡng số đề xuất từ tài liệu tham chiếu và scope khuyến mãi; không tuyên bố mức giá sàng lọc là biểu giá đã duyệt.

Khi viết lại quy tắc, đưa ngưỡng số có thể chạy ngay và ghi đề xuất, thay vì để một tham số chưa được cấp giá trị. Runner chỉ cung cấp :ngay_trich. Nếu không có căn cứ đặt trần giá, có thể minh họa bằng kiểm tra miền giá không âm theo hợp đồng, ngưỡng 0 dòng vi phạm, rồi hỏi nghiệp vụ riêng về trần. Không bịa trần giá để hoàn tất thẻ.

Trong header và trường Chiều, dùng đúng một nhãn `Chính xác`, `Đầy đủ`, `Nhất quán`, `Kịp thời`, `Duy nhất`, `Hợp lệ`. Không thêm từ "Tính" vào nhãn máy đọc. Owner là trách nhiệm nghiệp vụ, không phải tên nhóm chạy kiểm tra. Khi người dùng muốn ghi đội kỹ thuật vào Owner, trường đó không hợp lệ về nghĩa; giữ chưa xác định và ghi đội kỹ thuật ở Custodian, không tạo "ngoại lệ Owner".

## Chấm quy tắc

## Bảng kiểm, đủ cả 6 mới đạt

Đủ cả sáu tiêu chí mới đạt cấu trúc:

1. Chiều rõ, thuộc sáu chiều; kiểm được và đúng ý nghĩa.
2. CDE tồn tại, scope/chu kỳ và ngoại lệ xác định được.
3. Ngưỡng là số, có đơn vị và trạng thái đề xuất/đã duyệt.
4. Cách đo tái lập được, SQL đúng schema, NULL/JOIN/khóa trùng được xét.
5. Owner nghiệp vụ truy được về mapping; không dùng custodian.
6. Khi trượt có hành động, mức sự cố, người nhận và SLA hoặc nêu rõ đang chờ quyết định.

Trả `Đạt cấu trúc, chờ duyệt nghiệp vụ` hoặc `Chưa đạt` và mục trượt. Sau khi chấm một quy tắc chưa đạt, đưa một thẻ viết lại mang nhãn đề xuất, đủ các trường có căn cứ và SQL số đếm khi schema đã có. Không chỉ liệt kê lỗi rồi dừng. Giá trị thiếu quyết định giữ chờ xác nhận; phân biệt thiếu phê duyệt với thiếu cách đo. Không phê duyệt thay nhóm. Nếu owner chưa có thì thẻ chưa hoàn tất, không bịa để làm đủ trường. Không sửa CSV, không tự chặn pipeline hay gửi thông báo thật.
