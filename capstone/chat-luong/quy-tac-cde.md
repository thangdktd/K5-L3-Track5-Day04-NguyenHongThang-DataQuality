# Quy tắc chất lượng CaseCo, bản nháp AI

Nguồn: Codex. Học viên chưa chỉnh sửa hoặc duyệt. Tất cả ngưỡng, severity, hành động và SLA dưới đây là ĐỀ XUẤT, chưa áp dụng vận hành.

Owner của năm CDE chính chép từ nguồn trong owners.md. Với khóa/thời điểm khác, Owner chỉ kế thừa cấp bảng từ catalog, cần nhóm bổ sung mapping trước dùng skill sinh rule cho các cột đó.

SQL trả số đếm theo điều kiện dòng. Với ngưỡng phần trăm, so số đếm với mẫu số chuyến hoàn thành cùng lần trích. Các rule có thể chồng lặp, không cộng thành tổng dòng lỗi duy nhất.

DQ-R02/R06 chỉ sàng lọc nghi vấn. DQ-R10 cần xác nhận mô hình đối soát/hoàn tiền; chưa dùng để chặn tự động.

### DQ-R01 · Giá cước có mặt ở chuyến hoàn thành

| Trường | Giá trị |
|---|---|
| Chiều | Đầy đủ |
| CDE và phạm vi | `chuyen_di.gia_cuoc_vnd` · Chuyến hoàn thành mỗi lần trích |
| Ngưỡng | ≤ 0,5% chuyến hoàn thành; ĐỀ XUẤT, chưa duyệt |
| Đo bằng | `capstone/chat-luong/dq_rules.sql` DQ-R01; kiểm trước bước pipeline dùng cột, mỗi lần trích |
| Owner | Trưởng khối Vận hành |
| Khi trượt | Mở sự cố mức 2, báo Trưởng khối Vận hành, Steward miền và bên dùng; đề xuất, chưa phê duyệt |
| Phục vụ quyết định | Doanh thu theo kênh và/hoặc đặc trưng, thưởng tài xế theo downstream của cột |

**Nguồn:** Codex nháp từ schema Day 04, catalog/hợp đồng Day 03; học viên chưa duyệt. **Hành động khi trượt:** cách ly

### DQ-R02 · Sàng lọc nghi vấn sai thang tiền

| Trường | Giá trị |
|---|---|
| Chiều | Chính xác |
| CDE và phạm vi | `chuyen_di.gia_cuoc_vnd` · Chuyến hoàn thành không khuyến mãi, giá dương; chỉ sàng lọc nghi vấn |
| Ngưỡng | 0 dòng nghi vấn dưới 5000 VND chưa được đối soát; ĐỀ XUẤT, chưa duyệt |
| Đo bằng | `capstone/chat-luong/dq_rules.sql` DQ-R02; kiểm trước bước pipeline dùng cột, mỗi lần trích |
| Owner | Trưởng khối Vận hành |
| Khi trượt | Mở sự cố mức 3, báo Trưởng khối Vận hành, Steward miền và bên dùng; đề xuất, chưa phê duyệt |
| Phục vụ quyết định | Doanh thu theo kênh và/hoặc đặc trưng, thưởng tài xế theo downstream của cột |

**Nguồn:** Codex nháp từ schema Day 04, catalog/hợp đồng Day 03; học viên chưa duyệt. **Hành động khi trượt:** cảnh báo

### DQ-R03 · Miền trạng thái chuyến đi

| Trường | Giá trị |
|---|---|
| Chiều | Hợp lệ |
| CDE và phạm vi | `chuyen_di.trang_thai` · Tất cả chuyến mỗi lần trích |
| Ngưỡng | 0 dòng ngoài miền; ĐỀ XUẤT, chưa duyệt |
| Đo bằng | `capstone/chat-luong/dq_rules.sql` DQ-R03; kiểm trước bước pipeline dùng cột, mỗi lần trích |
| Owner | Trưởng khối Vận hành |
| Khi trượt | Mở sự cố mức 2, báo Trưởng khối Vận hành, Steward miền và bên dùng; đề xuất, chưa phê duyệt |
| Phục vụ quyết định | Doanh thu theo kênh và/hoặc đặc trưng, thưởng tài xế theo downstream của cột |

**Nguồn:** Codex nháp từ schema Day 04, catalog/hợp đồng Day 03; học viên chưa duyệt. **Hành động khi trượt:** cách ly

### DQ-R04 · Thứ tự thời gian của chuyến hoàn thành

| Trường | Giá trị |
|---|---|
| Chiều | Nhất quán |
| CDE và phạm vi | `chuyen_di.trang_thai` · Chuyến hoàn thành có hai thời điểm phân tích được |
| Ngưỡng | 0 dòng kết thúc trước đặt; ĐỀ XUẤT, chưa duyệt |
| Đo bằng | `capstone/chat-luong/dq_rules.sql` DQ-R04; kiểm trước bước pipeline dùng cột, mỗi lần trích |
| Owner | Trưởng khối Vận hành |
| Khi trượt | Mở sự cố mức 2, báo Trưởng khối Vận hành, Steward miền và bên dùng; đề xuất, chưa phê duyệt |
| Phục vụ quyết định | Doanh thu theo kênh và/hoặc đặc trưng, thưởng tài xế theo downstream của cột |

**Nguồn:** Codex nháp từ schema Day 04, catalog/hợp đồng Day 03; học viên chưa duyệt. **Hành động khi trượt:** cách ly

### DQ-R05 · Tài xế có mặt khi hoàn thành

| Trường | Giá trị |
|---|---|
| Chiều | Đầy đủ |
| CDE và phạm vi | `chuyen_di.tai_xe_id` · Chuyến hoàn thành, không áp cho hủy trước nhận |
| Ngưỡng | 0 dòng thiếu tài xế; ĐỀ XUẤT, chưa duyệt |
| Đo bằng | `capstone/chat-luong/dq_rules.sql` DQ-R05; kiểm trước bước pipeline dùng cột, mỗi lần trích |
| Owner | Trưởng khối Vận hành |
| Khi trượt | Mở sự cố mức 2, báo Trưởng khối Vận hành, Steward miền và bên dùng; đề xuất, chưa phê duyệt |
| Phục vụ quyết định | Doanh thu theo kênh và/hoặc đặc trưng, thưởng tài xế theo downstream của cột |

**Nguồn:** Codex nháp từ schema Day 04, catalog/hợp đồng Day 03; học viên chưa duyệt. **Hành động khi trượt:** cách ly

### DQ-R06 · Mã tài xế cần đối chiếu master

| Trường | Giá trị |
|---|---|
| Chiều | Hợp lệ |
| CDE và phạm vi | `chuyen_di.tai_xe_id` · Mã không NULL, chỉ kiểm định dạng đề xuất, không kết luận trùng người |
| Ngưỡng | 0 mã ngoài mẫu chưa được master xác nhận; ĐỀ XUẤT, chưa duyệt |
| Đo bằng | `capstone/chat-luong/dq_rules.sql` DQ-R06; kiểm trước bước pipeline dùng cột, mỗi lần trích |
| Owner | Trưởng khối Vận hành |
| Khi trượt | Mở sự cố mức 3, báo Trưởng khối Vận hành, Steward miền và bên dùng; đề xuất, chưa phê duyệt |
| Phục vụ quyết định | Doanh thu theo kênh và/hoặc đặc trưng, thưởng tài xế theo downstream của cột |

**Nguồn:** Codex nháp từ schema Day 04, catalog/hợp đồng Day 03; học viên chưa duyệt. **Hành động khi trượt:** cảnh báo

### DQ-R07 · Miền kênh bán

| Trường | Giá trị |
|---|---|
| Chiều | Hợp lệ |
| CDE và phạm vi | `chuyen_di.kenh` · Kênh có giá trị trên mọi chuyến |
| Ngưỡng | 0 giá trị ngoài miền; ĐỀ XUẤT, chưa duyệt |
| Đo bằng | `capstone/chat-luong/dq_rules.sql` DQ-R07; kiểm trước bước pipeline dùng cột, mỗi lần trích |
| Owner | Trưởng khối Vận hành |
| Khi trượt | Mở sự cố mức 2, báo Trưởng khối Vận hành, Steward miền và bên dùng; đề xuất, chưa phê duyệt |
| Phục vụ quyết định | Doanh thu theo kênh và/hoặc đặc trưng, thưởng tài xế theo downstream của cột |

**Nguồn:** Codex nháp từ schema Day 04, catalog/hợp đồng Day 03; học viên chưa duyệt. **Hành động khi trượt:** cách ly

### DQ-R08 · Kênh có mặt

| Trường | Giá trị |
|---|---|
| Chiều | Đầy đủ |
| CDE và phạm vi | `chuyen_di.kenh` · Tất cả chuyến |
| Ngưỡng | 0 dòng thiếu kênh; ĐỀ XUẤT, chưa duyệt |
| Đo bằng | `capstone/chat-luong/dq_rules.sql` DQ-R08; kiểm trước bước pipeline dùng cột, mỗi lần trích |
| Owner | Trưởng khối Vận hành |
| Khi trượt | Mở sự cố mức 2, báo Trưởng khối Vận hành, Steward miền và bên dùng; đề xuất, chưa phê duyệt |
| Phục vụ quyết định | Doanh thu theo kênh và/hoặc đặc trưng, thưởng tài xế theo downstream của cột |

**Nguồn:** Codex nháp từ schema Day 04, catalog/hợp đồng Day 03; học viên chưa duyệt. **Hành động khi trượt:** cách ly

Giải thích kết quả 0: tuần đang kiểm có thể không có loại vi phạm này. Kiểm tra tự tạo trong evidence/sql-tests chứng minh rule phát hiện được trường hợp hỏng tương ứng; không sửa rule chỉ để số vi phạm khác 0.

### DQ-R09 · Đơn vị của nguồn cho phép cộng trực tiếp

| Trường | Giá trị |
|---|---|
| Chiều | Nhất quán |
| CDE và phạm vi | `thanh_toan.don_vi` · Thanh toán thành công đưa vào tổng doanh thu VND |
| Ngưỡng | 0 dòng sai hoặc thiếu đơn vị VND; ĐỀ XUẤT, chưa duyệt |
| Đo bằng | `capstone/chat-luong/dq_rules.sql` DQ-R09; kiểm trước bước pipeline dùng cột, mỗi lần trích |
| Owner | Trưởng khối Tài chính |
| Khi trượt | Mở sự cố mức 1, báo Trưởng khối Tài chính, Steward miền và bên dùng; đề xuất, chưa phê duyệt |
| Phục vụ quyết định | Doanh thu theo kênh và/hoặc đặc trưng, thưởng tài xế theo downstream của cột |

**Nguồn:** Codex nháp từ schema Day 04, catalog/hợp đồng Day 03; học viên chưa duyệt. **Hành động khi trượt:** chặn

### DQ-R10 · Đối soát thanh toán và giá cước

| Trường | Giá trị |
|---|---|
| Chiều | Chính xác |
| CDE và phạm vi | `thanh_toan.so_tien` · Chuyến hoàn thành duy nhất, giá không âm, không khuyến mãi, có thanh toán VND đầy đủ; cần xác nhận đã đối soát xong và không hoàn tiền |
| Ngưỡng | 0 chuyến lệch VND sau đối soát; ĐỀ XUẤT, chưa duyệt |
| Đo bằng | `capstone/chat-luong/dq_rules.sql` DQ-R10; kiểm trước bước pipeline dùng cột, mỗi lần trích |
| Owner | Trưởng khối Tài chính |
| Khi trượt | Mở sự cố mức 2, báo Trưởng khối Tài chính, Steward miền và bên dùng; đề xuất, chưa phê duyệt |
| Phục vụ quyết định | Doanh thu theo kênh và/hoặc đặc trưng, thưởng tài xế theo downstream của cột |

**Nguồn:** Codex nháp từ schema Day 04, catalog/hợp đồng Day 03; học viên chưa duyệt. **Hành động khi trượt:** cảnh báo

### DQ-R11 · Khóa chuyến duy nhất

| Trường | Giá trị |
|---|---|
| Chiều | Duy nhất |
| CDE và phạm vi | `chuyen_di.chuyen_id` · Tất cả khóa không NULL; số dòng dư n-1 |
| Ngưỡng | 0 dòng dư; ĐỀ XUẤT, chưa duyệt |
| Đo bằng | `capstone/chat-luong/dq_rules.sql` DQ-R11; kiểm trước bước pipeline dùng cột, mỗi lần trích |
| Owner | Trưởng khối Vận hành |
| Khi trượt | Mở sự cố mức 2, báo Trưởng khối Vận hành, Steward miền và bên dùng; đề xuất, chưa phê duyệt |
| Phục vụ quyết định | Doanh thu theo kênh và/hoặc đặc trưng, thưởng tài xế theo downstream của cột |

**Nguồn:** Codex nháp từ schema Day 04, catalog/hợp đồng Day 03; học viên chưa duyệt. **Hành động khi trượt:** cách ly

### DQ-R12 · Độ trễ ghi nhận

| Trường | Giá trị |
|---|---|
| Chiều | Kịp thời |
| CDE và phạm vi | `chuyen_di.ghi_nhan_luc` · Chuyến hoàn thành có hai mốc phân tích được; chưa bao gồm thiếu mốc |
| Ngưỡng | 0 dòng ghi nhận trễ hơn 24 giờ; ĐỀ XUẤT, chưa duyệt |
| Đo bằng | `capstone/chat-luong/dq_rules.sql` DQ-R12; kiểm trước bước pipeline dùng cột, mỗi lần trích |
| Owner | Trưởng khối Vận hành |
| Khi trượt | Mở sự cố mức 3, báo Trưởng khối Vận hành, Steward miền và bên dùng; đề xuất, chưa phê duyệt |
| Phục vụ quyết định | Doanh thu theo kênh và/hoặc đặc trưng, thưởng tài xế theo downstream của cột |

**Nguồn:** Codex nháp từ schema Day 04, catalog/hợp đồng Day 03; học viên chưa duyệt. **Hành động khi trượt:** cảnh báo

### DQ-R13 · Thời điểm kết thúc không sau mốc trích

| Trường | Giá trị |
|---|---|
| Chiều | Kịp thời |
| CDE và phạm vi | `chuyen_di.ket_thuc_luc` · Mọi dòng có thời điểm kết thúc phân tích được |
| Ngưỡng | 0 dòng kết thúc sau mốc trích; ĐỀ XUẤT, chưa duyệt |
| Đo bằng | `capstone/chat-luong/dq_rules.sql` DQ-R13; kiểm trước bước pipeline dùng cột, mỗi lần trích |
| Owner | Trưởng khối Vận hành |
| Khi trượt | Mở sự cố mức 2, báo Trưởng khối Vận hành, Steward miền và bên dùng; đề xuất, chưa phê duyệt |
| Phục vụ quyết định | Doanh thu theo kênh và/hoặc đặc trưng, thưởng tài xế theo downstream của cột |

**Nguồn:** Codex nháp từ schema Day 04, catalog/hợp đồng Day 03; học viên chưa duyệt. **Hành động khi trượt:** cách ly

### DQ-R14 · Thời điểm kết thúc bắt buộc khi hoàn thành

| Trường | Giá trị |
|---|---|
| Chiều | Đầy đủ |
| CDE và phạm vi | `chuyen_di.ket_thuc_luc` · Chuyến hoàn thành |
| Ngưỡng | 0 dòng thiếu thời điểm kết thúc; ĐỀ XUẤT, chưa duyệt |
| Đo bằng | `capstone/chat-luong/dq_rules.sql` DQ-R14; kiểm trước bước pipeline dùng cột, mỗi lần trích |
| Owner | Trưởng khối Vận hành |
| Khi trượt | Mở sự cố mức 2, báo Trưởng khối Vận hành, Steward miền và bên dùng; đề xuất, chưa phê duyệt |
| Phục vụ quyết định | Doanh thu theo kênh và/hoặc đặc trưng, thưởng tài xế theo downstream của cột |

**Nguồn:** Codex nháp từ schema Day 04, catalog/hợp đồng Day 03; học viên chưa duyệt. **Hành động khi trượt:** cách ly

Giải thích kết quả 0: tuần đang kiểm có thể không có loại vi phạm này. Kiểm tra tự tạo trong evidence/sql-tests chứng minh rule phát hiện được trường hợp hỏng tương ứng; không sửa rule chỉ để số vi phạm khác 0.

### DQ-R15 · Thanh toán tham chiếu chuyến tồn tại

| Trường | Giá trị |
|---|---|
| Chiều | Nhất quán |
| CDE và phạm vi | `thanh_toan.chuyen_id` · Tất cả thanh toán; NOT EXISTS tránh nhân dòng do khóa nguồn trùng |
| Ngưỡng | 0 dòng mồ côi; ĐỀ XUẤT, chưa duyệt |
| Đo bằng | `capstone/chat-luong/dq_rules.sql` DQ-R15; kiểm trước bước pipeline dùng cột, mỗi lần trích |
| Owner | Trưởng khối Tài chính |
| Khi trượt | Mở sự cố mức 2, báo Trưởng khối Tài chính, Steward miền và bên dùng; đề xuất, chưa phê duyệt |
| Phục vụ quyết định | Doanh thu theo kênh và/hoặc đặc trưng, thưởng tài xế theo downstream của cột |

**Nguồn:** Codex nháp từ schema Day 04, catalog/hợp đồng Day 03; học viên chưa duyệt. **Hành động khi trượt:** cách ly

Giải thích kết quả 0: tuần đang kiểm có thể không có loại vi phạm này. Kiểm tra tự tạo trong evidence/sql-tests chứng minh rule phát hiện được trường hợp hỏng tương ứng; không sửa rule chỉ để số vi phạm khác 0.

### DQ-R16 · Khóa thanh toán duy nhất

| Trường | Giá trị |
|---|---|
| Chiều | Duy nhất |
| CDE và phạm vi | `thanh_toan.thanh_toan_id` · Tất cả khóa thanh toán không NULL; số dòng dư |
| Ngưỡng | 0 dòng dư; ĐỀ XUẤT, chưa duyệt |
| Đo bằng | `capstone/chat-luong/dq_rules.sql` DQ-R16; kiểm trước bước pipeline dùng cột, mỗi lần trích |
| Owner | Trưởng khối Tài chính |
| Khi trượt | Mở sự cố mức 2, báo Trưởng khối Tài chính, Steward miền và bên dùng; đề xuất, chưa phê duyệt |
| Phục vụ quyết định | Doanh thu theo kênh và/hoặc đặc trưng, thưởng tài xế theo downstream của cột |

**Nguồn:** Codex nháp từ schema Day 04, catalog/hợp đồng Day 03; học viên chưa duyệt. **Hành động khi trượt:** cách ly

Giải thích kết quả 0: tuần đang kiểm có thể không có loại vi phạm này. Kiểm tra tự tạo trong evidence/sql-tests chứng minh rule phát hiện được trường hợp hỏng tương ứng; không sửa rule chỉ để số vi phạm khác 0.

### DQ-R17 · Giá cước không âm

| Trường | Giá trị |
|---|---|
| Chiều | Hợp lệ |
| CDE và phạm vi | `chuyen_di.gia_cuoc_vnd` · Giá cước không NULL; giá 0 được giữ để xét khuyến mãi |
| Ngưỡng | 0 dòng âm; ĐỀ XUẤT, chưa duyệt |
| Đo bằng | `capstone/chat-luong/dq_rules.sql` DQ-R17; kiểm trước bước pipeline dùng cột, mỗi lần trích |
| Owner | Trưởng khối Vận hành |
| Khi trượt | Mở sự cố mức 2, báo Trưởng khối Vận hành, Steward miền và bên dùng; đề xuất, chưa phê duyệt |
| Phục vụ quyết định | Doanh thu theo kênh và/hoặc đặc trưng, thưởng tài xế theo downstream của cột |

**Nguồn:** Codex nháp từ schema Day 04, catalog/hợp đồng Day 03; học viên chưa duyệt. **Hành động khi trượt:** cách ly

### DQ-R18 · Thanh toán không phát sinh sau trích

| Trường | Giá trị |
|---|---|
| Chiều | Kịp thời |
| CDE và phạm vi | `thanh_toan.thoi_diem` · Thời điểm thanh toán phân tích được |
| Ngưỡng | 0 dòng sau mốc trích; ĐỀ XUẤT, chưa duyệt |
| Đo bằng | `capstone/chat-luong/dq_rules.sql` DQ-R18; kiểm trước bước pipeline dùng cột, mỗi lần trích |
| Owner | Trưởng khối Tài chính |
| Khi trượt | Mở sự cố mức 3, báo Trưởng khối Tài chính, Steward miền và bên dùng; đề xuất, chưa phê duyệt |
| Phục vụ quyết định | Doanh thu theo kênh và/hoặc đặc trưng, thưởng tài xế theo downstream của cột |

**Nguồn:** Codex nháp từ schema Day 04, catalog/hợp đồng Day 03; học viên chưa duyệt. **Hành động khi trượt:** cảnh báo
