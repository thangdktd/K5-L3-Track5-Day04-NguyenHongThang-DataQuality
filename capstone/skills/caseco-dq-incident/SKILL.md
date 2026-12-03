---
name: caseco-dq-incident
description: "Nháp nhật ký sự cố chất lượng dữ liệu CaseCo và điều tra khi được hỏi 'vì sao dữ liệu sai', 'doanh thu giảm', 'phân tích nguyên nhân gốc', '5 lần vì sao', '5 whys' hoặc 'data quality incident'."
---

# Nhật ký sự cố và nguyên nhân gốc CaseCo

1. Đánh mã D1, D2 và tiếp tục theo thứ tự cho các quan sát đã có. Kèm nguồn, mốc thời gian, quy tắc trượt và phạm vi ảnh hưởng nếu biết. Tách giả thuyết khỏi dữ kiện.
2. Bắt đầu từ tác động quan sát được. Viết tối đa 5 câu “vì sao” nối nhau, mỗi câu trả lời trích D tương ứng. Khi thiếu dữ kiện cho câu tiếp theo, dừng ở câu cuối có bằng chứng, để nguyên nhân gốc ở trạng thái chưa xác nhận và ghi **Cần hỏi thêm** gồm câu hỏi, người giữ dữ kiện và chứng từ cần đối chiếu.
3. Phân nhánh xương cá theo cơ chế có bằng chứng: con người, quy trình, hệ thống, dữ liệu đầu vào, đo lường hoặc môi trường. Ghi rõ nếu đó mới là nhánh điều tra.
4. Điền `assets/nhat-ky-mau.md`. Tra owner nghiệp vụ theo CDE trong `../caseco-dq-rule/references/owners.md` nếu skill đi cùng bộ. Nếu thiếu tệp, CDE hay xác nhận, ghi `cần nhóm điền`. Data Engineering hỗ trợ khoanh vùng kỹ thuật.
5. Đề xuất sửa ở nguồn và quy tắc phòng tái diễn, phân biệt việc đề xuất với việc đã thực hiện. Chỉ lưu nhật ký khi được yêu cầu sau khi nhóm xem bản nháp.

## Mức độ và SLA

Mốc tính từ lúc phát hiện. Các mức và giờ dưới đây là đề xuất cho lab, chờ owner duyệt để áp dụng.

| Mức | Khi nào | SLA khoanh vùng |
|---|---|---|
| 1 | Ảnh hưởng quyết định doanh thu, phân bổ ngân sách, chi trả hoặc thưởng tài xế sắp công bố, cần chặn đầu ra liên quan | 2 giờ |
| 2 | Ảnh hưởng một phần báo cáo hoặc nhóm tài xế, có thể cách ly phần sai và dùng phần đã kiểm | 8 giờ |
| 3 | Bất thường ít tác động tức thời, có thể rà soát song song khi báo cáo tiếp tục | 24 giờ |

## Ràng buộc

- “Nhân viên nhập sai”, “tài xế nhập sai” và “hệ thống lỗi” là mô tả hoặc giả thuyết. Hỏi bước xác thực, cơ chế cho phép lỗi lọt qua và ai chịu trách nhiệm về kiểm soát đó. Giữ trạng thái mở khi nguyên nhân hoặc xác nhận khắc phục còn thiếu.
- Không quy kết cá nhân, chế tạo năm dữ kiện, sửa file nguồn hoặc báo đã đóng khi chưa có xác nhận. Owner là chức danh nghiệp vụ theo CDE.
