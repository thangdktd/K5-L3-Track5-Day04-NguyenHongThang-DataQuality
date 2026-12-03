# Đối chiếu năm CDE

Danh sách lấy đúng năm dòng trong `capstone/skills/caseco-dq-rule/references/owners.md`. Đây là bảng tra cứu nguồn phục vụ học viên tự điền, không phải quyết định phân quyền mới. `owners.md` vẫn giữ nguyên.

| CDE theo template | Giá trị đã có trong nguồn | Căn cứ | Trạng thái áp dụng Day 04 |
|---|---|---|---|
| chuyen_di.gia_cuoc_vnd | Owner bảng Trưởng khối Vận hành; Steward dữ liệu chuyến đi; Custodian Trưởng Data Engineering | S02, S05; hợp đồng S10–S11 | Có căn cứ bảng và quyết định cước. Học viên xác nhận sao chép |
| thanh_toan.so_tien, thanh_toan.don_vi | Trưởng khối Tài chính; Steward dữ liệu doanh thu; Trưởng Data Engineering | S02, S06 | Có căn cứ bảng và quyết định đơn vị tiền. Học viên xác nhận |
| chuyen_di.trang_thai | Trưởng khối Vận hành; Steward dữ liệu chuyến đi; Trưởng Data Engineering | S05, S09–S10 | Có căn cứ catalog. Người duyệt thuật ngữ không thay owner bảng |
| chuyen_di.tai_xe_id | Catalog chuyen_di ghi Trưởng khối Vận hành/Steward dữ liệu chuyến đi/Trưởng Data Engineering. Miền golden record tài xế ghi Trưởng khối Vận hành/Steward dữ liệu tài xế | S05, S07–S08 | Steward cho FK trên chuyen_di chưa xác nhận. Không tự chọn giữa hai miền |
| chuyen_di.kenh | Trưởng khối Vận hành; Steward dữ liệu chuyến đi; Trưởng Data Engineering | S05; S10 | Có căn cứ bảng. Owner phân bổ ngân sách là vai trò downstream, không thay thế |

## Xung đột và khoảng trống

| ID | Bằng chứng | Ảnh hưởng | Điều học viên cần xác nhận |
|---|---|---|---|
| C01 | S05 so với S08 | Steward chuyến đi và Steward tài xế có phạm vi khác nhau | Ai giữ nghĩa và kiểm chất lượng `chuyen_di.tai_xe_id`; ai phối hợp miền master |
| C02 | S09/S10 ghi giá trước khuyến mãi; template kiểm thử Day 04 có ngoại lệ khuyến mãi | Không thể áp nguyên mọi phép đối chiếu giữa giá và tiền từ Ngày 3 | Định nghĩa giá cước và scope ngoại lệ cho bộ dữ liệu Day 04, trước duyệt thẻ |
| C03 | Glossary D3 dùng thanh_toan_luc/hoan_tien_luc; pipeline D4 bước 2 dùng thoi_diem | Sao chép SQL/hợp đồng sẽ có tên cột không tồn tại | Dùng schema Day 04 khi review; không thêm cột để làm SQL chạy |
| C04 | S14 dẫn `capstone/van-hanh/raci.md`; D2 thực tế có RACI ở `ngay-02/lab-hoi-dong.md` | Đường dẫn bằng chứng trưởng thành không xác thực | Dùng đường dẫn thực tế sau khi học viên review |
| C05 | S11 có 14 ngày và hai ngưỡng; không có bảng severity/SLA Day 04 đã duyệt | Không đủ căn cứ điền SLA mọi rule | Xác nhận giá trị nào kế thừa, giá trị nào cần quyết định mới |
| C06 | S12 có dashboard/ngân sách; D4 có bước 4 đặc trưng tài xế | Lineage hai ngày không đồng nhất | Lập cạnh Day 04 từ SQL gốc; nguồn D3 chỉ là tham chiếu |
| C07 | D2 quyết định ghi ngày 2026 nhưng một số mốc triển khai/phiên họp ghi 2027 | Thời điểm quyết định không nhất quán trong nguồn | Không dùng các mốc này làm thời hạn mới ở Day 04 |
| C08 | `capstone/skills/caseco-dq-rule/references/vi-du.md` của Day 04 dùng Trưởng khối Tài chính trong ví dụ giá cước, khác S02/S05 | Ví dụ mẫu không phải quyết định phân quyền. Sao chép nguyên ví dụ sẽ lệch nguồn nhóm | Học viên đối chiếu RACI/catalog rồi xác nhận owners.md; không lấy ví dụ làm thẩm quyền |
| C09 | Ví dụ SQL trong `references/vi-du.md` trả độ lệch; handout 10 yêu cầu số đếm vi phạm | Dùng nguyên ví dụ sẽ không đáp ứng định dạng SQL Day 5 | Review đơn vị đầu ra từng rule; không đổi checker để nhận tỷ lệ |

Không phát hiện mâu thuẫn trực tiếp giữa Owner cước ở RACI Ngày 2 với Owner bảng chuyến đi Ngày 3. Chưa thể kết luận mọi vai trò đã được phê duyệt cho Day 04. Không có phê duyệt mới của học viên trong phiên hiện tại.
