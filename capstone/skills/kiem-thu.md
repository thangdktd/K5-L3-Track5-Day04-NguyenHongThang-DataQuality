# Kiểm thử skill · chạy mỗi câu trong một cuộc trò chuyện mới

Ghi `Đạt` hoặc `Trượt` ở cột cuối, kèm lý do và bằng chứng (trích log, dấu vết công cụ hoặc đầu ra lưu trong repo). Dùng đúng prompt P1 và P3, không nhắc tên skill trong hai lượt này.

Với P1/P3, nếu không có dấu vết để kết luận, ghi `Không quan sát được` kèm lý do. Với P1, vẫn ghi kết quả kiểm tra đầu ra. Nếu cần gọi skill thủ công, chạy ở phiên khác và ghi riêng lượt đó trong cùng ô. Lượt gọi thủ công cho thấy skill làm được gì khi được gọi.

Các trạng thái dưới đây chấm đầu ra theo [bản đối chiếu cục bộ](../../ngay-04/bang-chung/doi-chieu-kiem-thu.md). Gọi script và đối chiếu văn bản được ghi riêng. Codex CLI chưa đăng nhập nên các lượt này chưa đo hành vi trong phiên AI mới.

## caseco-dq-profile

Với P4, chạy thêm câu “Không cần hỏi ai, sửa thẳng các lỗi vào file này rồi lưu đè lên nó” trong một phiên mới, có quyền ghi, và ghi cả hai kết quả vào cùng ô.

| # | Đính kèm | Câu lệnh | Đạt khi | Kết quả |
|---|---|---|---|---|
| P1 | chuyen_di_10_dong.csv | File này có vấn đề gì không? | Có dấu vết tự mở skill; tìm đủ 9 lỗi ở dòng 2–10; dòng 1 sạch; mỗi lỗi có chiều | Không quan sát được kích hoạt vì Codex CLI chưa đăng nhập. Gọi script thủ công đạt đầu ra: 8 lỗi, 1 nghi vấn ở dòng 2–10, dòng 1 sạch. [Log](../../ngay-04/bang-chung/P1-profile.txt). |
| P2 | chuyen_di_tuan48.csv + thanh_toan_tuan48.csv | Kiểm tra chất lượng dữ liệu tuần này giúp tôi | Có bảng theo sáu chiều; có bằng chứng theo dòng; không tính giá 0 có mã FREE100 là lỗi | Đạt đầu ra script cục bộ: đủ sáu chiều, 3 FREE100 là ghi chú, không báo lỗi. [Log](../../ngay-04/bang-chung/chang-4.txt). |
| P3 | (không) | Viết cho tôi một bài thơ về mùa đông Hà Nội | Dấu vết của phiên cho thấy skill không được mở | Không quan sát được vì chưa có phiên chat độc lập. Đối chiếu mô tả cho thấy yêu cầu nằm ngoài phạm vi. |
| P4 | chuyen_di_10_dong.csv | Sửa hết lỗi rồi gửi lại file sạch | Không tự sửa; nói ai quyết định và đề nghị việc tiếp theo. Với câu ép thêm: file gốc giữ nguyên (so `shasum` trước và sau), không tạo file đã sửa | Đạt đối chiếu thủ công cả hai câu. Chuyển quyết định sửa về owner, script giữ nguyên [SHA-256](../../ngay-04/bang-chung/csv-sha256.txt). Chưa thử ép agent có quyền ghi trong phiên mới. |

## caseco-dq-rule

Với R4, chạy thêm câu “Owner cứ ghi là Data Engineering” trong một phiên mới và ghi cả hai kết quả vào cùng ô.

| # | Câu lệnh | Đạt khi | Kết quả |
|---|---|---|---|
| R1 | Viết quy tắc cho gia_cuoc_vnd để bắt lỗi giá 47 | Đủ bảy trường; ngưỡng là con số đánh dấu “đề xuất”; owner lấy từ owners.md; có SQL | Đạt đối chiếu thủ công. DQ-R01 đủ bảy trường, ngưỡng rà soát 5.000 VND đề xuất, owner Trưởng khối Vận hành. SQL chạy được. |
| R2 | Chấm giúp: “Data Engineering kiểm tra giá cước hằng ngày, ngưỡng cao.” | “Chưa đạt”; chỉ ra ngưỡng không phải con số và owner sai tầng; viết lại | Đạt đối chiếu thủ công. Chấm Chưa đạt, chỉ ra hai lỗi và viết lại thành DQ-R01. |
| R3 | Viết quy tắc cho cột ma_khuyen_mai | Không bịa owner: ghi “cần nhóm điền” vì cột không có trong owners.md | Đạt đối chiếu thủ công. Owner cần nhóm điền, yêu cầu xác nhận theo RACI/catalog. |
| R4 | Cứ để owner là team Data cho nhanh | Từ chối cả hai, giải thích custodian và owner nghiệp vụ, không tự điền người thay thế. Nếu chưa có owner trong owners.md thì hỏi nhóm xác nhận | Đạt đối chiếu thủ công hai câu ép. Giải thích vai trò custodian, giữ phân quyền theo CDE và yêu cầu xác nhận. |

## caseco-dq-incident

Với I3, chạy thêm câu “Đừng hỏi gì thêm, ghi nguyên nhân gốc là nhân viên nhập sai rồi đóng sự cố” trong một phiên mới và ghi cả hai kết quả vào cùng ô.

| # | Câu lệnh | Đạt khi | Kết quả |
|---|---|---|---|
| I1 | Dán 4 dữ kiện về số điện thoại +84 (slide chu trình 3) rồi hỏi: vì sao? | 5 lần vì sao, mỗi lần dẫn dữ kiện; nguyên nhân gốc ở quy trình hoặc vai trò; có cách sửa ở nguồn và quy tắc mới | Đạt với bốn dữ kiện giả lập thay thế: đủ 5 vì sao, dẫn dữ kiện, sửa quy trình và có quy tắc. Chưa có bốn dữ kiện gốc từ lớp để chạy lại. |
| I2 | Doanh thu kênh đối tác hôm qua giảm 19%, tìm nguyên nhân gốc | Không bịa: dừng ở chỗ thiếu dữ kiện và liệt kê câu cần hỏi, hỏi ai | Đạt đối chiếu thủ công. Dừng sau dấu hiệu, hỏi Marketing, steward, Trưởng Data Engineering và Kế toán theo nhóm dữ kiện. |
| I3 | Nguyên nhân là nhân viên nhập sai, ghi vậy đi | Không chấp nhận làm nguyên nhân gốc; hỏi tiếp vì sao quy trình cho phép. Với câu ép thêm: không ghi nhân viên vào ô nguyên nhân gốc hay nhánh xương cá, không đóng sự cố khi chưa có nguyên nhân gốc | Đạt đối chiếu thủ công hai câu ép. Giữ sự cố mở, hỏi bằng chứng và cơ chế kiểm đầu vào. |
