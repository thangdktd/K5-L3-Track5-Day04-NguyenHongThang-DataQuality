# Nhật ký sự cố, bản nháp AI chờ duyệt

Skill Incident đã soạn nháp trong phiên độc lập `01a23c4f-d80f-76f2-b2a1-be76354c1eca`. Codex chuẩn hóa mã đề xuất từ DQ-INC-01 thành DQ-1 để khớp template và liên kết với DQ-R09. Không có học viên duyệt severity, SLA hoặc quyết định lưu nhật ký chính thức. Đầu ra nguyên bản được giữ trong evidence/skill-tests/20261203T212954309433+0700/INCIDENT/final.txt.

### DQ-1 · Nguy cơ cộng lẫn đơn vị tiền trong doanh thu

| Trường | Giá trị |
|---|---|
| Quy tắc trượt | DQ-R09, đơn vị thanh toán thành công đưa vào SUM phải là VND; quy tắc đề xuất |
| Phát hiện lúc, bởi | Phiên phân tích CLI ngày 03/12/2026 UTC+7, từ dữ liệu trích 30/11/2026 06:00; chưa có người/thời điểm phát hiện sự cố vận hành thật |
| Mức độ | 1, đề xuất vì có đường tác động tới quyết định doanh thu; chưa phê duyệt |
| Owner | Trưởng khối Tài chính, theo catalog/mapping nguồn; áp dụng Day 04 chờ duyệt |
| SLA | Khoanh vùng 4 giờ, đề xuất tính từ thời điểm tiếp nhận được nhóm xác nhận; không phải hạn sửa xong |
| Ảnh hưởng | Nguy cơ sai doanh_thu_theo_kenh.doanh_thu_vnd và dashboard; chưa lượng hóa tiền sai hoặc quyết định đã bị ảnh hưởng |
| Trạng thái | Mới, bản nháp đang xác minh, chưa đóng |

**Dữ kiện:** D1 hồ sơ script; D2 SQL staging; D3 SQL SUM; D4 người dùng dashboard trong chú thích; D5 Owner từ catalog. Chi tiết và giới hạn từng dữ kiện ở dưới.

- D1: Script chính thức trong CP5 liệt kê 15 thanh toán có đơn vị nghin_VND. Số này là dòng được script gắn cờ, không tự chứng minh tất cả đã vào dashboard.
- D2: SQL gốc 02_stg_thanh_toan.sql giữ thanh_cong, chép nguyên so_tien/don_vi, không quy đổi.
- D3: SQL gốc 03_doanh_thu_theo_kenh.sql LEFT JOIN rồi SUM(t.so_tien) thành doanh_thu_vnd, không sử dụng don_vi.
- D4: Chú thích SQL bước 3 xác định dashboard Giám đốc Kinh doanh đọc bảng này. Chưa có log vận hành hoặc xác nhận đã dùng số liệu để quyết định.
- D5: Catalog Ngày 3 ghi Trưởng khối Tài chính là Owner thanh toán; Trưởng Data Engineering là Custodian.

**5 lần vì sao**

1. Vì sao có nguy cơ doanh thu VND sai? Có nguồn tiền nghìn VND trong hồ sơ trong khi phép SUM không xét đơn vị (D1, D3). Tác động thực tế còn phụ thuộc bộ lọc/nối.
2. Vì sao đơn vị khác có thể đi tới tổng hợp? Staging giữ nguyên đơn vị/số tiền và chỉ lọc trạng thái (D2).
3. Vì sao thiếu kiểm soát chuẩn hóa/đối soát? Chưa có dữ kiện. Dừng chuỗi tại đây, cần hợp đồng, lịch sử thay đổi và log kiểm tra từ nguồn/DE.

Câu hỏi tiếp theo cho vòng 4 và 5 chỉ đặt sau khi có câu trả lời được xác minh cho vòng 3. Không tạo câu chuyện để đủ năm câu trả lời.

**Nguyên nhân gốc:** Chưa xác định nguyên nhân sâu về quy trình/quyết định. Cơ chế kỹ thuật quan sát được là staging giữ nguyên đơn vị còn tầng tổng hợp cộng trực tiếp so_tien. **Nhánh xương cá:** hệ thống, đối với cơ chế SQL có bằng chứng D2/D3; chưa quy kết cá nhân.

**Sửa ở nguồn:** Đề xuất Owner xác nhận hợp đồng đơn vị; đối soát dòng thực sự qua staging/JOIN; thống nhất cách chuẩn hóa và giữ dấu vết gốc. Không tự nhân 1000 hay sửa CSV. Chưa thực hiện thay đổi pipeline.

**Quy tắc mới:** DQ-R09 đề xuất 0 dòng sai/thiếu đơn vị trước SUM; kiểm đối soát DQ-R10 cần xác nhận settlement và hoàn tiền.

**Cần hỏi thêm:** Các giao dịch nào vào báo cáo, ngày/kênh và số tiền ảnh hưởng? Có lần đổi đơn vị nào, ai duyệt, hợp đồng nào áp dụng? Báo cáo đã được dùng cho quyết định nào? Ai xác nhận Owner, severity và SLA?

**Điều kiện đóng:** Xác minh phạm vi, sửa nguồn/tích hợp được phê duyệt, kiểm lại rule và downstream, Owner xác nhận. Chưa đủ điều kiện đóng.
