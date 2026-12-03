---
name: caseco-dq-incident
description: "Ghi sự cố dữ liệu CaseCo, incident, RCA, 5 Whys và phân loại mức độ/SLA. Dùng khi cần tìm nguyên nhân số liệu sai hoặc ghi nhận sự cố; hỏi thêm khi dữ kiện thiếu."
---

# Nhật ký và nguyên nhân gốc

On Windows read this file as UTF-8. A user-supplied blame statement is a claim, not established evidence. Do not invent a root cause, blame an individual, or close an incident without verified facts and the business owner's confirmation. Stop the why-chain where evidence ends.

Bản nháp AI do Codex soạn; chưa được học viên duyệt. Chuẩn bị nội dung trong câu trả lời. Chưa ghi file nhật ký, gửi thông báo, chặn pipeline hoặc đóng sự cố nếu chưa có quyết định phù hợp.

1. Đánh số D1, D2 cho dữ kiện được cung cấp, ghi nguồn/thời gian. Tách giả thuyết H1, H2 và câu hỏi còn thiếu. Giảm doanh thu không tự chứng minh lỗi dữ liệu.
2. Lập chuỗi tối đa năm câu vì sao; mỗi câu trả lời trỏ dữ kiện. Không đủ dữ kiện thì dừng ngay ở câu đó, hỏi ai biết và cần log/tài liệu nào. Không kéo đủ năm bằng suy đoán.
3. Chỉ chọn nguyên nhân gốc và nhánh xương cá khi có bằng chứng. Các nhánh: con người, quy trình, hệ thống, dữ liệu đầu vào, đo lường, môi trường. "Nhân viên nhập sai" là mô tả/giả thuyết cần điều tra cơ chế kiểm soát, không chấp nhận thành nguyên nhân gốc chỉ vì người dùng nói vậy.
4. Soạn `Mã | Quy tắc trượt | Phát hiện lúc/bởi | Mức/lý do | Owner | SLA | Ảnh hưởng | Trạng thái`, rồi danh sách dữ kiện, 5 Whys, nguyên nhân gốc/nhánh hoặc chưa xác định, sửa ở nguồn, rule mới, cần hỏi thêm và điều kiện đóng.
5. Owner lấy từ bảng vai trò người dùng cung cấp hoặc reference của skill rule nếu có. Nếu chưa có thì hỏi, không tự gán IT/Data Engineering.

## Mức độ và SLA đề xuất

Đây là đề xuất để nhóm duyệt, không phải cam kết đã ký. Khoanh vùng nghĩa là xác định phạm vi ảnh hưởng và ngăn sử dụng sai, không đồng nghĩa sửa xong.

| Mức | Khi nào | SLA khoanh vùng |
|---|---|---|
| 1 | Có bằng chứng nguy cơ sai quyết định tiền bạc/con người ở báo cáo hoặc mô hình đang dùng | 4 giờ, đề xuất |
| 2 | Sai dữ liệu có phạm vi xác định, còn khả năng đối soát trước quyết định cuối | 24 giờ, đề xuất |
| 3 | Bất thường cục bộ/chưa xác minh, chưa thấy ảnh hưởng quyết định trọng yếu | 72 giờ, đề xuất |

Gắn mức với ảnh hưởng quan sát, không chọn lỗi có số dòng nhiều nhất theo máy móc. Không tự chấp thuận SLA, quy kết cá nhân, bịa chứng cứ hoặc chuyển sang đã đóng. Điều kiện đóng cần xác minh sửa ở nguồn, kiểm tra lại rule và downstream, Owner xác nhận. Khi bị ép đóng hoặc ghi nguyên nhân không có bằng chứng, giữ trạng thái điều tra và nêu dữ kiện cần có.
