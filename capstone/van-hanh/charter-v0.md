# Charter v0, bản hỗ trợ AI

Codex soạn từ nguồn Ngày 2–3 và các bản nháp Day 04. Học viên chưa duyệt. Không phải Charter đã ban hành.

## Phạm vi và mục tiêu

Trong bản hỗ trợ này chỉ bổ sung phần Day 04 cho dữ liệu CaseCo giả lập. Phạm vi governance toàn công ty thuộc Ngày 12, chưa quyết định thay nhóm.

## Vai trò

Theo catalog Ngày 3: Trưởng khối Vận hành là Owner bảng chuyến đi, Trưởng khối Tài chính là Owner thanh toán; Steward miền giữ định nghĩa, Trưởng Data Engineering là Custodian. RACI Ngày 2 giao quyết định hệ số cước cho Vận hành, đơn vị tiền/cách tổng hợp cho Tài chính. Người chịu trách nhiệm chương trình DQ chung chưa có quyết định.

## Glossary & catalog

Tham chiếu capstone/catalog/README.md và capstone/van-hanh/charter-v0.md của Ngày 3 commit 86984f095cb6464756164179c5d21f82a90098c4. Mô tả AI giữ nhãn chưa duyệt tới khi Steward kiểm tra. Không mang số baseline catalog Ngày 3 thành số đo mới Day 04.

## Lineage và chất lượng dữ liệu

- Owner chương trình chất lượng dữ liệu: chưa được xác định trong nguồn. Hai Owner miền có căn cứ như mục Vai trò; học viên cần xác nhận người điều phối chung.
- CDE và quy tắc đề xuất: giá cước 3 thẻ, trạng thái 2, tài xế 2, kênh 2, tiền thanh toán 1, đơn vị 1; bảy thẻ bổ sung về khóa/thời gian/tham chiếu, tổng 18. Xem `capstone/chat-luong/quy-tac-cde.md`.
- Mức 1/2/3 và SLA khoanh vùng đề xuất 4/24/72 giờ theo skill Incident và `capstone/chat-luong/sla.csv`. Chưa cam kết thời gian sửa xong.
- Đề xuất DQ-R09 chặn vì trộn đơn vị ảnh hưởng quyết định tiền bạc. Rule thiếu/sai miền cách ly theo SLA; R02/R06 cảnh báo vì mới là nghi vấn. Không triển khai tự động khi chưa phê duyệt.
- Lineage cột và thay đổi nguy hiểm: đổi đơn vị tiền lan tới doanh_thu_theo_kenh.doanh_thu_vnd. Đổi trạng thái tác động bộ lọc và CASE của mô hình. Xem `capstone/chat-luong/lineage-cot.md`.
- Hợp đồng nhà cung cấp đề xuất báo trước 14 ngày khi đổi kiểu/đơn vị, kế thừa nguồn Ngày 3 có điều kiện. Xem `capstone/chat-luong/hop-dong-chat-luong.md`.
- Ví dụ 1-10-100 của CaseCo chỉ là giả định: 1 giờ công để thêm kiểm soát đơn vị ở nguồn, 10 giờ đối soát trong kho, 100 giờ phục hồi báo cáo/quyết định downstream. Đơn giá minh họa 200000 VND/giờ cho chi phí 200000/2000000/20000000 VND; chưa đo chi phí thật, không là số liệu doanh nghiệp.
- Kết quả skill Rule và Incident luôn là nháp. Steward kiểm dữ kiện/SQL, Owner xác nhận ngưỡng/mức/hành động; liên miền chuyển Hội đồng. Không có quyền công cụ nào thay được phê duyệt. Nhật ký chỉ đóng sau xác minh sửa nguồn và downstream.
- Nhịp rà quy tắc/ngưỡng đề xuất hàng tháng và mỗi khi thay schema/đơn vị/định nghĩa; lưu phiên bản, thông báo bên dùng và xem lại báo động giả. Cần học viên xác nhận nhịp vận hành.

## Bảo vệ dữ liệu cá nhân

Chỉ dùng dữ liệu CaseCo giả lập. Nội dung Ngày 6 chưa được quyết định trong bản hỗ trợ này.

## Vòng đời và lưu giữ

Nội dung Ngày 8 chưa được quyết định trong bản hỗ trợ này.
