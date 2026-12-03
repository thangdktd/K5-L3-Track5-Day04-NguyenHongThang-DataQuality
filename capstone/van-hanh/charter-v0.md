# Charter quản trị dữ liệu CaseCo · v0 · Cá nhân · @congcoderht

> Charter này lớn dần qua 13 ngày. Ngày 4 bắt buộc mục "Lineage và chất lượng dữ liệu" (mốc trước buổi Ngày 5). Mục "Glossary & catalog" chép từ repo Ngày 3. Các mục khác để nguyên dòng "Điền ở Ngày …".

## Phạm vi và mục tiêu

Điền ở Ngày 12.

## Vai trò

Chép bảng RACI nhóm làm ở Ngày 2 vào đây ở Ngày 12.

## Glossary & catalog

- Chủ tịch hội đồng dữ liệu bảo trợ và duyệt chuẩn chung. Steward dữ liệu trưởng vận hành catalog và glossary.
- Ngày 02/12/2026, độ phủ đủ owner, mô tả đã duyệt và nhãn dữ liệu cá nhân là 8/11 bảng, sau đó lên 11/11 khi nhóm hoàn thiện golden record tài xế.
- Đến 02/03/2027, mục tiêu là 100% độ phủ cho bộ dữ liệu trọng yếu và tối thiểu 95% bảng được lấy mẫu vượt kiểm tra chất lượng mô tả.
- Mô tả do AI nháp có nhãn `[AI, chưa duyệt]`, chỉ tính vào độ phủ sau khi steward đối chiếu dữ liệu. Không đưa giá trị cá nhân vào prompt.
- Nghiệp vụ hoặc steward đề xuất thuật ngữ. Steward rà sự kiện, thời gian và nguồn. Trưởng khối duyệt thuật ngữ nội bộ, Chủ tịch hội đồng dữ liệu duyệt thuật ngữ liên khối. Ghi phiên bản, ngày hiệu lực và ánh xạ thuật ngữ ngừng dùng.
- Rà các thay đổi hằng tháng, rà toàn diện hằng quý. Lấy mẫu 10% bảng mỗi quý để đối chiếu đơn vị, nguồn và ngữ nghĩa với báo cáo, đồng thời loại mô tả chưa duyệt và owner kỹ thuật khỏi số đo độ phủ.

[Charter Ngày 3 của Nhóm 1B](https://github.com/congcoderht/K5-L3-Track5-Day03-Nhom1B-MetadataCatalog/blob/main/capstone/van-hanh/charter-v0.md)

## Lineage và chất lượng dữ liệu

- Owner chương trình chất lượng dữ liệu: Chủ tịch hội đồng dữ liệu (đề xuất). Trưởng khối Vận hành và Trưởng khối Tài chính giữ trách nhiệm theo CDE.
- Có 3 quy tắc cho giá cước, 2 cho trạng thái, 2 cho mã tài xế, 1 cho kênh, 2 cho số tiền và 1 cho đơn vị. Có 4 quy tắc hỗ trợ trên mã chuyến và thời điểm ghi nhận, kết thúc. [Thẻ quy tắc](../chat-luong/quy-tac-cde.md)
- Mức 1 khoanh vùng trong 2 giờ khi quyết định trọng yếu bị ảnh hưởng. Mức 2 trong 8 giờ nếu có thể cách ly. Mức 3 trong 24 giờ với bất thường ít tác động. Các mốc tính từ khi phát hiện và chờ nhóm duyệt. [SLA](../chat-luong/sla.csv)
- DQ-R03, DQ-R09 và DQ-R12 chặn đầu ra chịu ảnh hưởng do mất chuyến, sai đơn vị hoặc đếm trùng. DQ-R01 và DQ-R11 cảnh báo để rà cước thấp hoặc dữ liệu đến trễ. Các kiểm còn lại cách ly phạm vi có vấn đề.
- Lineage ưu tiên cảnh báo thay đổi đơn vị thanh toán. Lỗi đi qua staging và tác động trực tiếp lên tổng VND dùng để chia ngân sách. [Lineage cột](../chat-luong/lineage-cot.md)
- Đề xuất báo trước 14 ngày khi đổi kiểu hoặc đơn vị. Hai owner miền duyệt tác động ở phần mình trước khi đổi. [Hợp đồng](../chat-luong/hop-dong-chat-luong.md)
- Ví dụ 1-10-100 cho đổi nhầm đơn vị HK02. Giả định 250.000 VND mỗi giờ công. Ràng buộc nguồn mất 1 giờ (250.000 VND), khoanh vùng và nạp lại mất 10 giờ (2.500.000 VND), để lọt tốn 20 giờ xử lý cộng 20.000.000 VND ngân sách giả định phân bổ sai (25.000.000 VND). Đây là ước lượng minh họa chi phí, độc lập với số hụt trên lô tuần 48.
- Steward kiểm bằng chứng từng dòng và SQL do `caseco-dq-rule` nháp. Owner duyệt phạm vi, ngưỡng, SLA và hành động. Với `caseco-dq-incident`, nhóm xác minh từng dữ kiện trước khi ghi nguyên nhân gốc hoặc đổi trạng thái.
- Dự kiến rà ngưỡng mỗi tháng và sau khi đổi schema, đơn vị, khuyến mãi hoặc logic báo cáo. Dùng lô sạch và lô có lỗi để kiểm báo động giả và khả năng phát hiện trước khi phê duyệt.

## Bảo vệ dữ liệu cá nhân

Điền ở Ngày 6.

## Vòng đời và lưu giữ

Điền ở Ngày 8.
