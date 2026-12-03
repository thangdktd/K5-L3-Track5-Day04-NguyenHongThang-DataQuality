# Quy tắc chất lượng cho CDE · Cá nhân · @congcoderht

> DQ-R01–DQ-R06 là sáu thẻ của phần trong giờ. Các thẻ còn lại mở rộng bộ kiểm trước Ngày 5. Owner lấy từ [bảng phân quyền](../skills/caseco-dq-rule/references/owners.md). Ngưỡng, mức và SLA là bản nháp do Codex đề xuất; cần nhóm và owner duyệt trước khi áp dụng.

### DQ-R01 · Cước dương thấp bất thường

| Trường | Giá trị |
|---|---|
| Chiều | Chính xác |
| CDE và phạm vi | `chuyen_di.gia_cuoc_vnd` · Chuyến hoàn thành không có mã khuyến mãi, có giá dương |
| Ngưỡng | 0 dòng cước dương dưới 5.000 VND mỗi lô, ngưỡng rà soát đề xuất |
| Đo bằng | `dq_rules.sql` DQ-R01 · đếm vi phạm khi nạp lô, lịch dự kiến 06:00 hằng ngày theo giờ Việt Nam |
| Owner | Trưởng khối Vận hành |
| Khi trượt | Mở sự cố mức 3, báo Steward dữ liệu chuyến đi |
| Phục vụ quyết định | Tài chính quyết định khoản cước cần đối chiếu. Giá thấp là nghi vấn cho đến khi xác minh nguồn tính cước. |

**Nguồn:** Codex, nháp theo catalog Ngày 3 và dữ liệu tuần 48, chờ nhóm duyệt.
**Hành động khi trượt:** cảnh báo

### DQ-R02 · Chuyến hoàn thành có giá cước

| Trường | Giá trị |
|---|---|
| Chiều | Đầy đủ |
| CDE và phạm vi | `chuyen_di.gia_cuoc_vnd` · Chuyến hoàn thành |
| Ngưỡng | 0 chuyến thiếu giá mỗi lô |
| Đo bằng | `dq_rules.sql` DQ-R02 · đếm vi phạm khi nạp lô, lịch dự kiến 06:00 hằng ngày theo giờ Việt Nam |
| Owner | Trưởng khối Vận hành |
| Khi trượt | Mở sự cố mức 2, báo Tài chính và nhóm Khoa học dữ liệu |
| Phục vụ quyết định | Tài chính đối soát cước và Data Science tính cước trung bình. |

**Nguồn:** Codex, nháp theo catalog Ngày 3 và dữ liệu tuần 48, chờ nhóm duyệt.
**Hành động khi trượt:** cách ly

### DQ-R03 · Trạng thái thuộc danh mục

| Trường | Giá trị |
|---|---|
| Chiều | Hợp lệ |
| CDE và phạm vi | `chuyen_di.trang_thai` · Mọi chuyến |
| Ngưỡng | 0 chuyến ngoài hai giá trị hoan_thanh và huy mỗi lô |
| Đo bằng | `dq_rules.sql` DQ-R03 · đếm vi phạm khi nạp lô, lịch dự kiến 06:00 hằng ngày theo giờ Việt Nam |
| Owner | Trưởng khối Vận hành |
| Khi trượt | Mở sự cố mức 1, báo Marketing và nhóm Khoa học dữ liệu |
| Phục vụ quyết định | Bảo vệ bộ lọc chuyến hoàn thành và điều kiện tính đặc trưng. |

**Nguồn:** Codex, nháp theo catalog Ngày 3 và dữ liệu tuần 48, chờ nhóm duyệt.
**Hành động khi trượt:** chặn

### DQ-R04 · Trình tự thời gian chuyến hoàn thành

| Trường | Giá trị |
|---|---|
| Chiều | Nhất quán |
| CDE và phạm vi | `chuyen_di.trang_thai` · Chuyến hoàn thành có hai mốc thời gian đọc được |
| Ngưỡng | 0 chuyến kết thúc trước lúc đặt mỗi lô |
| Đo bằng | `dq_rules.sql` DQ-R04 · đếm vi phạm khi nạp lô, lịch dự kiến 06:00 hằng ngày theo giờ Việt Nam |
| Owner | Trưởng khối Vận hành |
| Khi trượt | Mở sự cố mức 2, báo Steward dữ liệu chuyến đi và Marketing |
| Phục vụ quyết định | Marketing chọn đúng ngày ghi nhận cho doanh thu. |

**Nguồn:** Codex, nháp theo catalog Ngày 3 và dữ liệu tuần 48, chờ nhóm duyệt.
**Hành động khi trượt:** cách ly

### DQ-R05 · Chuyến hoàn thành có mã tài xế

| Trường | Giá trị |
|---|---|
| Chiều | Đầy đủ |
| CDE và phạm vi | `chuyen_di.tai_xe_id` · Chuyến hoàn thành |
| Ngưỡng | 0 chuyến thiếu mã tài xế mỗi lô |
| Đo bằng | `dq_rules.sql` DQ-R05 · đếm vi phạm khi nạp lô, lịch dự kiến 06:00 hằng ngày theo giờ Việt Nam |
| Owner | Trưởng khối Vận hành |
| Khi trượt | Mở sự cố mức 2, báo Steward dữ liệu tài xế và nhóm Khoa học dữ liệu |
| Phục vụ quyết định | Quy trách nhiệm đúng tài xế khi tính thưởng. |

**Nguồn:** Codex, nháp theo catalog Ngày 3 và dữ liệu tuần 48, chờ nhóm duyệt.
**Hành động khi trượt:** cách ly

### DQ-R06 · Mã tài xế dùng định danh chuẩn

| Trường | Giá trị |
|---|---|
| Chiều | Duy nhất |
| CDE và phạm vi | `chuyen_di.tai_xe_id` · Mọi chuyến có mã tài xế |
| Ngưỡng | 0 mã tham chiếu ngoài dạng TX + 4 chữ số mỗi lô |
| Đo bằng | `dq_rules.sql` DQ-R06 · đếm vi phạm khi nạp lô, lịch dự kiến 06:00 hằng ngày theo giờ Việt Nam |
| Owner | Trưởng khối Vận hành |
| Khi trượt | Mở sự cố mức 2, báo Steward dữ liệu tài xế và nhóm Khoa học dữ liệu |
| Phục vụ quyết định | Tránh tách một tài xế thành hai hồ sơ. Steward xác minh mã qua bảng ánh xạ. |

**Nguồn:** Codex, nháp theo catalog Ngày 3 và dữ liệu tuần 48, chờ nhóm duyệt.
**Hành động khi trượt:** cách ly

### DQ-R07 · Giá là số nguyên không âm

| Trường | Giá trị |
|---|---|
| Chiều | Hợp lệ |
| CDE và phạm vi | `chuyen_di.gia_cuoc_vnd` · Mọi chuyến có giá |
| Ngưỡng | 0 giá âm hoặc sai kiểu mỗi lô, giá 0 nằm trong miền số |
| Đo bằng | `dq_rules.sql` DQ-R07 · đếm vi phạm khi nạp lô, lịch dự kiến 06:00 hằng ngày theo giờ Việt Nam |
| Owner | Trưởng khối Vận hành |
| Khi trượt | Mở sự cố mức 2, báo Tài chính và nhóm Khoa học dữ liệu |
| Phục vụ quyết định | Tránh giá âm làm sai đối soát và giá trung bình tài xế. |

**Nguồn:** Codex, nháp theo catalog Ngày 3 và dữ liệu tuần 48, chờ nhóm duyệt.
**Hành động khi trượt:** cách ly

### DQ-R08 · Kênh đúng danh mục

| Trường | Giá trị |
|---|---|
| Chiều | Hợp lệ |
| CDE và phạm vi | `chuyen_di.kenh` · Mọi chuyến |
| Ngưỡng | 0 chuyến ngoài ba kênh ung_dung, doi_tac, doanh_nghiep mỗi lô |
| Đo bằng | `dq_rules.sql` DQ-R08 · đếm vi phạm khi nạp lô, lịch dự kiến 06:00 hằng ngày theo giờ Việt Nam |
| Owner | Trưởng khối Vận hành |
| Khi trượt | Mở sự cố mức 2, báo Marketing và Steward dữ liệu chuyến đi |
| Phục vụ quyết định | Giữ doanh thu theo đúng ba nhóm phân bổ ngân sách. |

**Nguồn:** Codex, nháp theo catalog Ngày 3 và dữ liệu tuần 48, chờ nhóm duyệt.
**Hành động khi trượt:** cách ly

### DQ-R09 · Thu thành công theo đơn vị VND

| Trường | Giá trị |
|---|---|
| Chiều | Hợp lệ |
| CDE và phạm vi | `thanh_toan.don_vi` · Thanh toán thành công |
| Ngưỡng | 0 giao dịch có đơn vị thiếu hoặc khác VND mỗi lô |
| Đo bằng | `dq_rules.sql` DQ-R09 · đếm vi phạm khi nạp lô, lịch dự kiến 06:00 hằng ngày theo giờ Việt Nam |
| Owner | Trưởng khối Tài chính |
| Khi trượt | Mở sự cố mức 1, báo Steward dữ liệu doanh thu và Marketing |
| Phục vụ quyết định | Chặn doanh thu sai đơn vị trước quyết định ngân sách. |

**Nguồn:** Codex, nháp theo catalog Ngày 3 và dữ liệu tuần 48, chờ nhóm duyệt.
**Hành động khi trượt:** chặn

### DQ-R10 · Đối soát cước và khoản thu

| Trường | Giá trị |
|---|---|
| Chiều | Nhất quán |
| CDE và phạm vi | `thanh_toan.so_tien` · Thanh toán thành công VND đơn lẻ, có số tiền hợp lệ, ghép đúng một chuyến hoàn thành không khuyến mãi và có cước từ 5.000 VND |
| Ngưỡng | 0 giao dịch lệch trên 1.000 VND mỗi lô, dung sai đề xuất |
| Đo bằng | `dq_rules.sql` DQ-R10 · đếm vi phạm khi nạp lô, lịch dự kiến 06:00 hằng ngày theo giờ Việt Nam |
| Owner | Trưởng khối Tài chính |
| Khi trượt | Mở sự cố mức 2, báo Steward dữ liệu doanh thu và Kế toán |
| Phục vụ quyết định | Khoanh vùng khoản thu lệch để Kế toán kiểm chứng giao dịch. |

**Nguồn:** Codex, nháp theo catalog Ngày 3 và dữ liệu tuần 48, chờ nhóm duyệt.
**Hành động khi trượt:** cách ly

### DQ-R11 · Dữ liệu tới kho đúng hạn

| Trường | Giá trị |
|---|---|
| Chiều | Kịp thời |
| CDE và phạm vi | `chuyen_di.ghi_nhan_luc` · Chuyến có hai mốc đo được, lấy lúc kết thúc hoặc lúc đặt đối với chuyến hủy không có giờ kết thúc |
| Ngưỡng | 0 chuyến vào kho trễ hơn 2 giờ mỗi lô, SLA độ trễ đề xuất |
| Đo bằng | `dq_rules.sql` DQ-R11 · đếm vi phạm khi nạp lô, lịch dự kiến 06:00 hằng ngày theo giờ Việt Nam |
| Owner | Trưởng khối Vận hành |
| Khi trượt | Mở sự cố mức 3, báo Trưởng Data Engineering và Marketing |
| Phục vụ quyết định | Gắn cờ độ tươi trước khi dùng số liệu trong ngày. |

**Nguồn:** Codex, nháp theo catalog Ngày 3 và dữ liệu tuần 48, chờ nhóm duyệt.
**Hành động khi trượt:** cảnh báo

### DQ-R12 · Một dòng cho một chuyến đi

| Trường | Giá trị |
|---|---|
| Chiều | Duy nhất |
| CDE và phạm vi | `chuyen_di.chuyen_id` · Mọi mã chuyến có giá trị |
| Ngưỡng | 0 bản ghi thừa theo mã mỗi lô. Mã có n dòng tính n − 1 vi phạm |
| Đo bằng | `dq_rules.sql` DQ-R12 · đếm vi phạm khi nạp lô, lịch dự kiến 06:00 hằng ngày theo giờ Việt Nam |
| Owner | Trưởng khối Vận hành |
| Khi trượt | Mở sự cố mức 1, báo Marketing và nhóm Khoa học dữ liệu |
| Phục vụ quyết định | Tránh đếm lặp doanh thu và lượt đặt tài xế. |

**Nguồn:** Codex, nháp theo catalog Ngày 3 và dữ liệu tuần 48, chờ nhóm duyệt.
**Hành động khi trượt:** chặn

### DQ-R13 · Không kết thúc sau mốc trích

| Trường | Giá trị |
|---|---|
| Chiều | Hợp lệ |
| CDE và phạm vi | `chuyen_di.ket_thuc_luc` · Chuyến có thời điểm kết thúc đọc được |
| Ngưỡng | 0 chuyến có thời điểm kết thúc sau lúc trích mỗi lô |
| Đo bằng | `dq_rules.sql` DQ-R13 · đếm vi phạm khi nạp lô, lịch dự kiến 06:00 hằng ngày theo giờ Việt Nam |
| Owner | Trưởng khối Vận hành |
| Khi trượt | Mở sự cố mức 2, báo Marketing và nhóm Khoa học dữ liệu |
| Phục vụ quyết định | Giữ ngày doanh thu và đặc trưng chuyến cuối trong phạm vi đã quan sát. |

**Nguồn:** Codex, nháp theo catalog Ngày 3 và dữ liệu tuần 48, chờ nhóm duyệt.
**Hành động khi trượt:** cách ly

### DQ-R14 · Chuyến hoàn thành có thời điểm kết thúc

| Trường | Giá trị |
|---|---|
| Chiều | Đầy đủ |
| CDE và phạm vi | `chuyen_di.ket_thuc_luc` · Chuyến hoàn thành |
| Ngưỡng | 0 chuyến thiếu lúc kết thúc mỗi lô |
| Đo bằng | `dq_rules.sql` DQ-R14 · đếm vi phạm khi nạp lô, lịch dự kiến 06:00 hằng ngày theo giờ Việt Nam |
| Owner | Trưởng khối Vận hành |
| Khi trượt | Mở sự cố mức 2, báo Steward dữ liệu chuyến đi và Marketing |
| Phục vụ quyết định | Giữ doanh thu có ngày tổng hợp. Quy tắc kiểm riêng trường hợp thiếu mốc, tuần 48 chưa gặp. |

**Nguồn:** Codex, nháp theo catalog Ngày 3 và dữ liệu tuần 48, chờ nhóm duyệt.
**Hành động khi trượt:** cách ly

### DQ-R15 · Khoản thu thành công có số tiền hợp lệ

| Trường | Giá trị |
|---|---|
| Chiều | Hợp lệ |
| CDE và phạm vi | `thanh_toan.so_tien` · Thanh toán thành công |
| Ngưỡng | 0 khoản thu trống, âm hoặc sai kiểu mỗi lô |
| Đo bằng | `dq_rules.sql` DQ-R15 · đếm vi phạm khi nạp lô, lịch dự kiến 06:00 hằng ngày theo giờ Việt Nam |
| Owner | Trưởng khối Tài chính |
| Khi trượt | Mở sự cố mức 2, báo Kế toán và Steward dữ liệu doanh thu |
| Phục vụ quyết định | Giữ tiền thu có thể cộng đúng. Tuần 48 số tiền vẫn là số nguyên dù một số giao dịch sai đơn vị. |

**Nguồn:** Codex, nháp theo catalog Ngày 3 và dữ liệu tuần 48, chờ nhóm duyệt.
**Hành động khi trượt:** cách ly
