---
name: caseco-dq-rule
description: "Viết, đo bằng SQLite và chấm quy tắc chất lượng dữ liệu CaseCo khi có yêu cầu 'viết quy tắc', 'chấm giúp', 'ngưỡng cho CDE', 'SQL kiểm lỗi', 'data quality rule' hoặc 'scorecard'."
---

# Viết và chấm quy tắc chất lượng CaseCo

1. Xác định CDE, tập dòng và quyết định cần bảo vệ. Hỏi lại nếu thiếu thông tin làm đổi phạm vi kiểm.
2. Đọc `references/owners.md` trước khi soạn. Tra đúng bảng và cột, giữ nguyên chức danh được ghi nhận. Với CDE chưa có, ghi `cần nhóm điền` và yêu cầu xác nhận theo catalog/RACI. Nếu người dùng chỉ yêu cầu gán Data, IT hoặc Data Engineering, từ chối thay owner và giải thích họ thực hiện vai trò custodian. Đừng tự thay bằng một chức danh khác. Nếu vẫn cần soạn quy tắc, để owner chưa chốt cho đến khi nhóm xác nhận.
3. Soạn đủ bảy trường từ `assets/the-quy-tac.md`. Đề xuất ngưỡng số kèm đơn vị, phạm vi, chu kỳ và lý do gắn với quyết định. Đánh dấu **đề xuất** khi chưa được owner duyệt. Áp dụng ngoại lệ hợp lệ trước khi tính tỷ lệ, chẳng hạn giá 0 có mã FREE100.
4. Viết một truy vấn SQLite chỉ đọc trên bảng gốc, trả về một số đo với ý nghĩa rõ ràng. Trong bộ quy tắc của repo, trả số dòng vi phạm và dùng `:ngay_trich` khi cần mốc trích. Kiểm theo điều kiện tổng quát, không gắn với ID hay ngày của bộ mẫu.

## Chấm quy tắc

Trả **Đạt** hoặc **Chưa đạt**, nêu mục trượt và đưa bản nháp chỉnh sửa. Tra lại owner dù ví dụ trong `references/vi-du.md` có chức danh. Nếu thiếu dữ kiện phê duyệt, ghi rõ trường cần chốt.

## Bảng kiểm, đủ cả 6 mới đạt

1. Chọn đúng một chiều chất lượng cho điều kiện cần kiểm.
2. Ghi rõ CDE dạng bảng.cột, tập dòng áp dụng và quyết định cần bảo vệ.
3. Có ngưỡng số với đơn vị, mẫu số khi dùng tỷ lệ và kỳ đo.
4. Có điều kiện hoặc SQL đo lặp lại được, ghi lịch chạy và xử lý ngoại lệ.
5. Có owner nghiệp vụ là chức danh khớp nguồn phân quyền.
6. Có việc cần làm khi trượt, mức sự cố và bên nhận thông báo.

## Ràng buộc

- Không gán phòng ban, nhóm kỹ thuật hoặc custodian làm owner, kể cả trong bản nháp. Không duyệt owner hay ngưỡng thay nhóm.
- Không áp ngưỡng 100% cho mọi quy tắc. Có thể đề xuất 0 vi phạm cho miền giá trị đã xác định, còn ngưỡng bất thường cần bằng chứng, ngoại lệ và xác nhận của owner.
- Không sửa CSV, không chuẩn hóa giá trị trước khi đo lỗi và không chạy SQL ghi dữ liệu.
