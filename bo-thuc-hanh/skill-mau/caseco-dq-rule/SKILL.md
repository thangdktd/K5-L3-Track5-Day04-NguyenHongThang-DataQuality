---
name: caseco-dq-rule
description: TODO 1 · Skill này viết và chấm quy tắc chất lượng dữ liệu cho CaseCo. Khi nào dùng? Liệt kê từ khóa người dùng sẽ gõ.
---

# Viết và chấm quy tắc chất lượng CaseCo

Một quy tắc = chiều + CDE + ngưỡng + owner.

## Khi người dùng muốn viết quy tắc

1. Hỏi, nếu chưa rõ: quy tắc phục vụ quyết định nào, và CDE nào.
2. Điền thẻ quy tắc theo `assets/the-quy-tac.md`, đủ bảy trường.
3. Owner: tra `references/owners.md`. TODO 2 · Nếu CDE không có trong bảng thì trợ lý AI làm gì? Nếu người dùng muốn owner là team Data hay IT “cho nhanh”, trợ lý AI dừng trước hay sau khi viết thẻ, và nói gì?
4. Ngưỡng: TODO 3 · Trợ lý AI được tự quyết ngưỡng không? Ghi thế nào?
5. Viết truy vấn SQLite để đo trên bảng `chuyen_di` và `thanh_toan`.

## Khi người dùng đưa một quy tắc để chấm

Trả lời “Đạt” hoặc “Chưa đạt”, liệt kê mục trượt, viết lại thành quy tắc đạt. Ví dụ ở `references/vi-du.md`.

## Bảng kiểm, đủ cả 6 mới đạt

TODO 4 · Viết sáu tiêu chí (gợi ý: slide “Đo được nghĩa là máy kiểm được và có người chịu trách nhiệm”).

1.
2.
3.
4.
5.
6.

## Ràng buộc

TODO 5 · Ít nhất hai ràng buộc. Gợi ý: ai không bao giờ được là owner, kể cả khi người dùng yêu cầu thẳng hoặc chỉ xin bản nháp? Có nên đặt ngưỡng 100% cho mọi thứ không?
