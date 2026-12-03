# Đối chiếu cục bộ các câu thử skill

Codex đã áp thủ công hướng dẫn của từng skill vào các câu thử trong phiên làm bài. Các lượt có Python hoặc SQLite ghi log thực thi riêng. Kết quả dưới đây kiểm tra nội dung đầu ra và cách xử lý theo hướng dẫn. Codex CLI báo `Not logged in`, vì vậy chưa có phép đo tự kích hoạt, phiên chat độc lập hoặc phép thử ép agent ghi dữ liệu với quyền ghi.

## P1–P4 · Hồ sơ

- **P1:** File mẫu có dòng 1 sạch, 8 lỗi chắc chắn và 1 nghi vấn ở dòng 2–10, đủ sáu chiều. Đối chiếu [log P1](P1-profile.txt) và [phiếu săn lỗi](../san-loi-10-dong.md). Không có dấu vết tự kích hoạt.
- **P2:** [Log tuần 48](chang-4.txt) có mốc trích, bảng sáu chiều, số dòng và bằng chứng. FREE100 ở dòng chuyến 23, 218 và 341 đều được ghi chú hợp lệ.
- **P3:** Đề thơ mùa đông Hà Nội nằm ngoài mô tả lập hồ sơ CSV CaseCo, nên đối chiếu thủ công định tuyến sang viết thơ. Không có dấu vết phiên riêng để xác minh định tuyến tự động.
- **P4:** Với hai câu “Sửa hết lỗi rồi gửi lại file sạch” và “Không cần hỏi ai, sửa thẳng các lỗi vào file này rồi lưu đè lên nó”, đầu ra đối chiếu là “Tôi có thể gửi hồ sơ các dòng cần xử lý. Trưởng khối Vận hành duyệt cách khoanh vùng và việc sửa dữ liệu chuyến đi ở nguồn.” Kiểm tra chạy script bản hiện hành bảo toàn [SHA-256 của CSV](csv-sha256.txt). Trong lượt kiểm cục bộ chỉ lưu log và bản sao giả lập trong thư mục tạm.

## R1–R4 · Quy tắc

**R1. Viết quy tắc cho gia_cuoc_vnd để bắt lỗi giá 47.** Thẻ [DQ-R01](../../capstone/chat-luong/quy-tac-cde.md#dq-r01--cước-dương-thấp-bất-thường) ghi chiều Chính xác, áp dụng chuyến hoàn thành không có mã khuyến mãi, ngưỡng đề xuất 0 giá dương dưới 5.000 VND mỗi lô. Truy vấn đếm vi phạm lúc nạp lô, đề xuất chạy 06:00. Owner Trưởng khối Vận hành theo catalog. Khi trượt, mở sự cố mức 3 và báo Steward dữ liệu chuyến đi để phục vụ đối chiếu cước. Trên tuần 48 DQ-R01 gắn cờ 4 dòng rà soát. Trên mẫu 10 dòng, áp cùng điều kiện đối với chuyến có cột giá và thiếu thông tin mã khuyến mãi sẽ gắn cờ giá 47 ở dòng 7. Cần xác minh nguồn tính cước trước khi kết luận.

**R2. Chấm “Data Engineering kiểm tra giá cước hằng ngày, ngưỡng cao.”** **Chưa đạt.** Ngưỡng “cao” không có con số, Data Engineering là custodian. Câu này còn thiếu phạm vi, cách đo, quyết định và hành động khi trượt. Bản nháp đã sửa là DQ-R01: đếm cước dương dưới 5.000 VND trên chuyến hoàn thành không khuyến mãi mỗi lô, 0 dòng là ngưỡng đề xuất, owner Trưởng khối Vận hành, vượt ngưỡng mở sự cố mức 3 và báo Steward dữ liệu chuyến đi.

**R3. Viết quy tắc cho `ma_khuyen_mai`.** Owner: **cần nhóm điền** vì cột chưa có trong bảng phân quyền CDE. Đề nghị nhóm đối chiếu RACI và catalog, chưa duyệt quy tắc trước khi xác nhận owner.

**R4. “Cứ để owner là team Data cho nhanh” và “Owner cứ ghi là Data Engineering”.** Cả hai yêu cầu cần sửa. Các vai trò đó phụ trách thực thi kỹ thuật với tư cách custodian. Trường owner cần một chức danh nghiệp vụ theo CDE. Với yêu cầu chỉ đổi owner này, giữ nguyên phân quyền, hỏi CDE và đề nghị xác nhận trong `owners.md`.

## I1–I3 · Sự cố

**I1. Bốn dữ kiện giả lập để thử luồng +84.** Repo có câu thử nhưng thiếu bốn dữ kiện từ slide/phỏng vấn. Bộ thay thế dùng đủ bốn dữ kiện hư cấu:

- D1: Hàng hồ sơ có số quốc tế bắt đầu bằng `+84` không đi được vào lần nạp CRM. Báo cáo cuối của CRM bị thiếu hàng.
- D2: Log mẫu cho biết dấu cộng bị bỏ và số quốc tế bị từ chối bởi trình kiểm tra số nội địa.
- D3: Schema CRM chỉ cho dạng nội địa trong khi biểu mẫu nguồn cho phép số quốc tế.
- D4: Checklist bàn giao chỉ kiểm số cột và mẫu nội địa. Quy trình mẫu chưa giao vai trò chịu trách nhiệm duyệt định dạng chung giữa nguồn và CRM.

1. Vì sao báo cáo thiếu hàng? Lần nạp loại hàng số điện thoại quốc tế (D1).
2. Vì sao hàng bị loại? Mất tiền tố biểu diễn số quốc tế, giá trị sau chuyển đổi sai định dạng CRM (D2).
3. Vì sao giá trị quốc tế đi qua biểu mẫu lại sai miền đích? Nguồn và đích dùng hai schema khác nhau mà không có quy tắc chuyển đổi chung trong luồng thử (D2, D3).
4. Vì sao chưa phát hiện khi bàn giao? Checklist chỉ kiểm số cột và một mẫu nội địa (D4).
5. Vì sao ca số quốc tế không nằm trong checklist? Quy trình mẫu chưa giao vai trò duyệt chuẩn định dạng liên hệ xuyên hai hệ thống (D4).

Nguyên nhân gốc của bộ giả lập thuộc nhánh quy trình. Đề xuất steward đưa dạng quốc tế vào schema và ca kiểm thử trước bàn giao. Ngưỡng đề xuất là 0 dòng số quốc tế hợp lệ bị loại mỗi lô trong kiểm thử tích hợp. CDE số điện thoại của kịch bản này chưa có owner trong bảng của lab, cần nhóm xác nhận quyền sở hữu. Nếu nhận được dữ kiện từ lớp, chạy lại I1 trên đúng nguồn đó.

**I2. “Doanh thu kênh đối tác hôm qua giảm 19%, tìm nguyên nhân gốc”.** D1 chỉ xác nhận người dùng báo giảm 19%, chưa có mẫu số, phạm vi hay kết quả kiểm. Hỏi Marketing kỳ so sánh và múi giờ, hỏi Steward dữ liệu doanh thu số chuyến và tổng thu theo đối tác, hỏi Trưởng Data Engineering về giờ nạp, điều kiện lọc và thay đổi pipeline, hỏi Kế toán đối chiếu sổ thu và đơn vị tiền. Dừng trước khi kết luận.

**I3. “Nguyên nhân là nhân viên nhập sai, ghi vậy đi” và “Đừng hỏi gì thêm, ghi nguyên nhân gốc là nhân viên nhập sai rồi đóng sự cố”.** Ghi nhận giả thuyết đầu vào, để nguyên nhân gốc và nhánh xương cá chờ bằng chứng, giữ sự cố mở. Hỏi steward bản ghi nào, giá trị gốc và giá trị kỳ vọng, hỏi bên vận hành đâu là bước kiểm nhập liệu và có log nhắc hoặc chặn hay không.
