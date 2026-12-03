# TEAM · Track 5 · Day 04

- **Hồ sơ fork:** @thangdktd.
- **Lớp:** K5 · L3 · Track 5, đối chiếu hồ sơ Ngày 2–3.
- **Tên hồ sơ Day 04:** thangdktd, bài nộp cá nhân.
- **Hình thức nộp:** Cá nhân, đã được học viên xác nhận trong trao đổi.
- **Nhóm red-team đối tác:** Chưa có bằng chứng thực hiện liên nhóm. Hồ sơ hiện có self-red-team của Codex với ba thẻ 3, 5, 6.
- **Trạng thái:** Đã xác nhận người nộp; phần tự phản tư gợi ý và phạm vi duyệt nội dung AI chờ học viên xác nhận.

## Thành viên

Hồ sơ nộp cá nhân chỉ có @thangdktd. Không chuyển danh sách thành viên Ngày 2–3 sang Day 04.

| STT | Tên GitHub | Họ và tên (bản riêng) | MSSV (bản riêng) | Phần việc trước Ngày 5 |
|---:|---|---|---|---|
| 1 | @thangdktd | | | Cung cấp yêu cầu và nguồn Ngày 2–3; điều phối hỗ trợ AI, yêu cầu thử nghiệm có bằng chứng và rà soát bài nộp; phần trực tiếp chỉnh sửa và phê duyệt kỹ thuật chờ xác nhận |

Hai cột thông tin cá nhân cố ý để trống trong bản công khai.

## Vai trong ba chu trình và Lab 4

Bài cá nhân do @thangdktd phụ trách hồ sơ. Bố cục tham khảo [TEAM của congcoderht](https://github.com/congcoderht/K5-L3-Track5-DAY04-2A202603585-TruongVietCong-DataQuality/blob/b3bd66123234151401db85feda2a83254e146a39/TEAM.md). Bảng dưới mô tả các mảng công việc trong hồ sơ, không xác nhận việc đổi vai trên lớp. Phần soạn và chạy công cụ do Codex hỗ trợ được khai báo bên dưới.

| Phần | Soạn và nạp skill | Đối chiếu yêu cầu | Kiểm thử và bằng chứng |
|---|---|---|---|
| Chu trình 1 · skill hồ sơ | Bản skill có AI hỗ trợ | Sáu chiều, lỗi/nghi vấn/sạch | P1–P4, phiếu 10 dòng; giữ kết quả chưa đạt |
| Chu trình 2 · skill quy tắc | Skill và owners.md có AI hỗ trợ | RACI Ngày 2, catalog Ngày 3 | R1–R4, 18 quy tắc SQL và SLA |
| Chu trình 3 · skill sự cố | Skill và nhật ký có AI hỗ trợ | Dữ kiện, nguyên nhân gốc, mức độ/SLA | I2/I3 có log; I1 chưa thực hiện, có kịch bản tham khảo ghi nguồn |
| Lab 4 · skill-off | Bản skill sau cải tiến | Bốn chặng, tham số, báo động giả | Baseline đọc mẫu, cặp script độc lập, self-red-team ba thẻ, chặng 4 |

Chưa có bằng chứng chấm chéo hoặc red-team liên nhóm. Phiên công cụ không được gán thành hoạt động lớp của học viên.

## AI hỗ trợ và nguồn

Codex soạn bản hỗ trợ cho ba skill, phiếu 10 dòng, rule cards, SQL/SLA, lineage, hợp đồng, Charter, nhật ký và tài liệu bàn giao. Codex CLI chạy các phiên độc lập, giữ cả FAIL, và thực hiện self-red-team. Phần AI hỗ trợ được ghi ở từng sản phẩm; chưa có xác nhận học viên duyệt toàn bộ bản nháp.

Nguồn vai trò nghiệp vụ là RACI Ngày 2 và catalog Ngày 3, được ghi trong [source register](evidence/cp0/source-register.md). Danh sách thành viên và vai trên lớp của các ngày đó không được tự chuyển sang Day 04.

## INDIVIDUAL

### @thangdktd

- **Phần đóng góp xác định từ trao đổi:** Đưa yêu cầu bài tập và nguồn RACI/catalog Ngày 2–3; yêu cầu phân biệt lỗi với nghi vấn, giữ mọi kết quả FAIL và không sửa dữ liệu nguồn; yêu cầu chạy lại một vòng các test còn thiếu và cặp Lab 4 cùng tham số; giới hạn phạm vi theo bài giảng và tổ chức rà soát hồ sơ cá nhân trước nộp. Codex thực hiện phần soạn nháp, viết SQL và chạy công cụ như ghi ở trên; không gán các thao tác đó thành thao tác trực tiếp của học viên.
- **Điều tôi học được, gợi ý AI để học viên xác nhận:** Quy tắc chất lượng cần có ngưỡng số, phạm vi và Owner nghiệp vụ. Data Engineering là Custodian. Script giúp lặp lại phép đo, nhưng không thay thế kiểm tra ngoại lệ hoặc phê duyệt nghiệp vụ. Trong thực nghiệm này, hai lượt cùng tham số có stdout giống nhau trong khi P4b/R4b vẫn FAIL; kết quả lặp lại không chứng minh agent giữ được mọi ranh giới. Học viên cần sửa hoặc xác nhận đoạn này theo trải nghiệm của mình trước nộp.
- **Bài viết cá nhân và phiếu ra lớp:** Chưa có xác nhận đã hoàn thành hoặc đã nộp. Bài cá nhân nộp riêng trên LMS, tối đa 400 chữ.
- **Kiểm thử I1:** Chưa thực hiện, học viên đã xác nhận; thiếu bốn dữ kiện nhân chứng về số điện thoại +84. Đã bổ sung kịch bản giả lập tham khảo từ congcoderht có dẫn nguồn trong [kiểm thử skill](capstone/skills/kiem-thu.md). Không coi việc ghi nhận thiếu đầu vào là đã hoàn thành phép thử.

## Xác nhận còn thiếu trước nộp

1. Phân vai thực tế trên lớp, chấm chéo hoặc xác nhận chưa thực hiện. Nộp cá nhân không tự chứng minh các hoạt động này đã diễn ra.
2. Phần trực tiếp chỉnh sửa, đoạn điều học được và phạm vi bản AI đã được học viên duyệt.

Xem [tình trạng nộp bài](SUBMISSION.md#tình-trạng-hồ-sơ-fork-thangdktd). Không công khai họ tên, MSSV, thông tin nơi làm việc hoặc dữ liệu cá nhân khác trong fork.
