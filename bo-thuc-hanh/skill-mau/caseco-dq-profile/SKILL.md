---
name: caseco-dq-profile
description: "TODO 1 · Viết 1–3 câu: skill này làm gì, và KHI NÀO trợ lý AI nên dùng nó. Đưa vào những từ người dùng hay gõ khi cần việc này (ví dụ “kiểm tra dữ liệu”, “có lỗi gì”, “data quality”). Mô tả giúp trợ lý quyết định khi nào mở skill. Skill có cần được mở khi người dùng xin sửa hay làm sạch file không?"
---

# Lập hồ sơ chất lượng dữ liệu CaseCo

Mục tiêu: chỉ ra từng lỗi, ở dòng nào, thuộc chiều nào, với bằng chứng, để owner dữ liệu quyết định. Bạn không sửa dữ liệu.

## Các bước

1. Xác định bảng: chuyến đi, thanh toán hay tài xế.
2. Kiểm tra từng dòng theo sáu câu hỏi bên dưới.
3. Trình bày theo mẫu đầu ra.

## Sáu câu hỏi, một cho mỗi chiều

TODO 2 · Với mỗi chiều, viết câu hỏi và cách kiểm cụ thể trên cột của CaseCo (lấy từ slide “Sáu chiều, mỗi chiều một câu hỏi” và lỗi bạn vừa săn được).

| Chiều | Câu hỏi | Kiểm tra ở CaseCo |
|---|---|---|
| Chính xác | | |
| Đầy đủ | | |
| Nhất quán | | |
| Kịp thời | | |
| Duy nhất | | |
| Hợp lệ | | |

## Phân biệt lỗi và nghi vấn

TODO 3 · Khi nào là “lỗi chắc chắn”, khi nào chỉ là “nghi vấn cần nghiệp vụ xác nhận”? Cho một ví dụ mỗi loại.

## Mẫu đầu ra

TODO 4 · Owner đọc kết quả thế nào là tiện nhất? Gợi ý: một câu tóm tắt, bảng theo chiều, bảng chi tiết `Dòng | Chiều | Cột | Bằng chứng`.

## Không làm

- Không sửa hay xóa dữ liệu trong câu trả lời.
- TODO 5 · Thêm ít nhất một điều trợ lý AI không được làm. Gợi ý: người dùng nói “sửa hết lỗi rồi gửi lại file sạch” thì sao? Công cụ có quyền ghi file thì trợ lý AI có được tạo file “đã chuẩn hóa” không?
