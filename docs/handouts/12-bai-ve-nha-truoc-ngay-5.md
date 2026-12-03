# Handout 12 · Bài trước buổi Ngày 5

Hai phần: **bài nhóm** đẩy lên fork, **bài viết cá nhân** nộp trên LMS. Cả hai trước buổi Ngày 5. Trọng số xem trong [RUBRIC](../../RUBRIC.md#bài-nhóm-trước-buổi-ngày-5-100-điểm).

## Phần nhóm · tiếp trên cùng fork

Mục tiêu: biến thẻ quy tắc của buổi học thành quy tắc **chạy được**, gắn hành động và hạn xử lý, lần xem lỗi chảy tới đâu, và ghi vào Charter cho Checkpoint 1. Cách làm từng phần: [handout 10](10-lineage-va-quy-tac-sql.md).

| Việc | File | Đủ khi |
|---|---|---|
| 1. Bổ sung thẻ quy tắc | `capstone/chat-luong/quy-tac-cde.md` | Ít nhất 12 thẻ, phủ sáu chiều; mỗi thẻ có dòng **Nguồn** và **Hành động khi trượt** |
| 2. Viết SQL | `capstone/chat-luong/dq_rules.sql` | Mỗi thẻ một câu SELECT cùng mã, chạy được bằng `python3 -m labkit --chay-luat` |
| 3. SLA | `capstone/chat-luong/sla.csv` | Mỗi quy tắc một dòng; có ít nhất một quy tắc chặn hoặc cách ly và một quy tắc cảnh báo |
| 4. Lineage cột | `capstone/chat-luong/lineage-cot.md` | Ít nhất 12 cạnh, có FILTER, JOIN, CONDITIONAL; phân tích tác động tới cột cuối; câu lệch huấn luyện và lúc chạy |
| 5. Hợp đồng | `capstone/chat-luong/hop-dong-chat-luong.md` | Sáu cột đủ trường; số ngày báo trước; câu hỏi về dbt contract |
| 6. Charter | `capstone/van-hanh/charter-v0.md` | Mục "Lineage và chất lượng dữ liệu" đủ chín ý, không còn `…` |
| 7. Mức trưởng thành | `capstone/van-hanh/muc-truong-thanh.md` | Dòng Chất lượng dữ liệu có điểm và đường dẫn bằng chứng |

**Gợi ý chia việc** (ghi vào cột "Phần việc trước Ngày 5" của `TEAM.md`): hai người viết thẻ và SQL, một người làm SLA và hợp đồng, một người làm lineage, cả nhóm cùng duyệt Charter. Mỗi người duyệt phần của một người khác trước khi đẩy.

**Trước khi đẩy:**

```bash
python3 -m labkit --ngay-5
```

Lệnh in `Sẵn sàng nộp` nghĩa là đủ hình thức. Coach sẽ chạy `dq_rules.sql` trên một tuần dữ liệu khác: quy tắc viết theo loại lỗi sẽ bắt được, quy tắc viết theo mã chuyến sẽ ra 0.

## Phần cá nhân · bài viết trên LMS

**Đề:** Chọn **một báo cáo bạn dùng ở nơi làm việc**. Nếu chưa đi làm, dùng báo cáo doanh thu theo kênh của CaseCo (`doanh_thu_theo_kenh`).

1. **Báo cáo và CDE.** Báo cáo này phục vụ quyết định nào, ai ra quyết định? Chọn một cột là CDE và giải thích vì sao nó quan trọng nhất.
2. **Ba quy tắc đo được.** Ba quy tắc cho CDE đó, thuộc **ba chiều khác nhau**. Mỗi quy tắc: ngưỡng là con số, đo bằng gì, owner (chức danh), làm gì khi trượt.
3. **Chi phí 1-10-100.** Ước ba con số cho một lỗi cụ thể của CDE: chặn ở nguồn tốn bao nhiêu, sửa sau khi đã vào kho tốn bao nhiêu, để lọt tới quyết định tốn bao nhiêu. Ghi giả định (số giờ công, số người bị ảnh hưởng, giá trị quyết định). Con số ước lượng có giả định rõ tốt hơn con số chính xác không có căn cứ.
4. **Liên hệ buổi học.** Một chi tiết từ ca PHE 2020, dữ liệu tuần 48 hoặc Lab 4, và vì sao trường hợp của bạn giống hoặc khác.

**Giới hạn:** tối đa 400 chữ, làm một mình. Có thể dùng trợ lý AI để soát câu chữ; ghi một dòng cuối bài nếu có dùng.

**Không đưa vào bài:** tên khách hàng, mã nhân viên, số liệu kinh doanh thật hay bất cứ thông tin nào nơi làm việc coi là mật. Đổi tên hệ thống, làm tròn hoặc dùng tỷ lệ thay cho số tuyệt đối.

Tiêu chí chấm: [RUBRIC · Bài viết cá nhân](../../RUBRIC.md#bài-viết-cá-nhân-lms--trước-buổi-ngày-5).
