# Hợp đồng chất lượng, bản nháp AI

Nguồn: Codex dựa schema Day 04 và hợp đồng Ngày 3 v1.0 tại commit 86984f095cb6464756164179c5d21f82a90098c4. Chưa được học viên hoặc bên cung cấp ký duyệt. Các cam kết mới, số ngày và hành động là đề xuất kế thừa có điều kiện.

**Bên cung cấp:** Ứng dụng chuyến đi do Trưởng khối Vận hành làm Owner; hệ thống thanh toán do Trưởng khối Tài chính làm Owner, theo catalog Ngày 3.

**Bên sử dụng:** Data Engineering vận hành pipeline, người dùng báo cáo doanh thu và nhóm Khoa học dữ liệu chấm điểm tài xế.

**Owner hợp đồng (chức danh):** Chưa có quyết định về một Owner chung cho hai nguồn; giữ hai Owner miền nêu trên và chuyển Hội đồng xác nhận cơ chế phối hợp.

| Cột | Kiểu | Đơn vị hoặc định dạng | Miền giá trị hợp lệ | Quy tắc (mã) | Chiều ODCS |
|---|---|---|---|---|---|
| chuyen_di.gia_cuoc_vnd | INTEGER | VND | Không âm; bắt buộc khi hoàn thành; giá 0 có ngoại lệ khuyến mãi | DQ-R01, DQ-R02, DQ-R17 | completeness, accuracy, conformity |
| chuyen_di.trang_thai | TEXT | Enum | hoan_thanh, huy; không NULL | DQ-R03, DQ-R04 | conformity, consistency |
| chuyen_di.tai_xe_id | TEXT | Mã tham chiếu master | Bắt buộc khi hoàn thành; mẫu TX và 4 số là sàng lọc, alias cần master xác nhận | DQ-R05, DQ-R06 | completeness, conformity |
| chuyen_di.kenh | TEXT | Enum | ung_dung, doi_tac, doanh_nghiep; không NULL | DQ-R07, DQ-R08 | conformity, completeness |
| thanh_toan.so_tien | INTEGER | VND khi đưa vào SUM doanh thu | Đối soát theo chuyến, trạng thái, khuyến mãi và đơn vị; chưa khẳng định hoàn tiền đã được phản ánh | DQ-R10 | accuracy, consistency |
| thanh_toan.don_vi | TEXT | Đơn vị tiền | VND cho dòng được cộng trực tiếp; đơn vị khác phải có hợp đồng quy đổi riêng | DQ-R09 | conformity, consistency |

## Cam kết đề xuất

Giá cước không âm và đúng VND 100% theo hợp đồng Ngày 3. Tỷ lệ đủ giá/thời gian của chuyến hoàn thành ít nhất 99,5% theo scope nguồn; DQ-R01 chỉ đo phần thiếu giá, DQ-R04/R14 bổ sung thời gian. Các mức còn lại theo thẻ đề xuất, chưa ký thành cam kết mới. SLA khoanh vùng 4/24/72 giờ là đề xuất, không phải hạn sửa xong.

**Số ngày báo trước khi đổi kiểu hoặc đơn vị:** 14

Đây là số ngày kế thừa đề xuất từ hợp đồng Ngày 3, chờ xác nhận phạm vi hai nguồn.

**Khi bên cung cấp vi phạm hợp đồng, ai quyết định chặn pipeline:** Owner nghiệp vụ của miền liên quan xác nhận theo đề xuất; vấn đề liên miền chuyển Chủ tịch hội đồng dữ liệu, cần quyết định Day 04. Data Engineering thực thi kỹ thuật sau quyết định, không thay Owner.

**dbt contract có bắt được đổi đơn vị không:** Không nếu chỉ kiểm tên và kiểu cột: 74000 VND và 74 nghìn VND đều là INTEGER. Phải kiểm don_vi, nghĩa tiền và quy tắc đối soát. Chưa cấu hình hay thực thi dbt trong bài này.
