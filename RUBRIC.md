# Rubric · Track 5 · Ngày 4

Bốn phần được chấm: **Lab 4 theo nhóm (100 điểm)**, **phiếu ra lớp cá nhân (trên giấy)**, **bài nhóm trước Ngày 5 (100 điểm, có phần chấm tự động)** và **bài viết cá nhân trước Ngày 5**. Phiếu săn lỗi, ba skill và file kiểm thử không chấm riêng: chúng là bằng chứng cho tiêu chí "Ba skill" của Lab 4.

## Ba lỗi bị trừ ở mọi bài

1. **Ngưỡng không phải con số.** "Giá cước phải hợp lý", "dữ liệu kịp thời" không kiểm được. Ngưỡng có số, đơn vị và phạm vi (theo ngày, theo kênh, trên chuyến hoàn thành...).
2. **Owner là Data Engineering, IT hay một phòng ban.** Owner là chức danh nghiệp vụ chịu trách nhiệm về ý nghĩa và cách dùng dữ liệu; Data Engineering là custodian.
3. **Sửa dữ liệu thay vì ghi và khoanh vùng lỗi.** Skill hoặc nhóm "làm sạch" CSV để quy tắc xanh là che lỗi. Lỗi được ghi sự cố, báo owner, sửa ở nguồn.

## Lab 4 · Skill-off (nhóm · 100 điểm)

Bốn tiêu chí. Mỗi tiêu chí chấm một trong ba mức: **đủ điểm**, **nửa điểm** hoặc **0**. Điểm tối đa giữ đúng tỉ lệ 2/4/2/2 trong phiếu của giảng viên, quy về thang 100. Chấm trên các file `ngay-04/` và `capstone/skills/` ở nhánh `main` của fork. **Dưới 60 điểm:** nhóm sửa trên fork trước buổi sau.

| Tiêu chí | Đủ điểm | Nửa điểm | 0 |
|---|---|---|---|
| **Ba skill** (20 · 10 · 0) | Ba skill có `name` đúng chuẩn và trùng tên thư mục, `description` nói làm gì và khi nào dùng, cùng bằng chứng chạy. P1/P3 có kết quả thử tự kích hoạt hoặc ghi rõ vì sao không quan sát được. P1, R1, R2, R4, I1, I2 có bằng chứng đạt yêu cầu về đầu ra, có thể dùng lượt gọi thủ công ghi riêng | Hai skill đạt yêu cầu về cấu trúc và bằng chứng chạy, hoặc ba skill có bằng chứng chạy nhưng còn thiếu mô tả phạm vi hoặc bằng chứng đầu ra | Dưới hai skill có bằng chứng chạy |
| **Hồ sơ tuần 48** (40 · 20 · 0) | Sau khi thêm script, bắt được phần lớn loại lỗi giảng viên cài (theo đáp án của coach), hai lần chạy chặng 2 có bảng chi tiết khớp về loại lỗi, dòng và số lượng khi dùng cùng cách nhóm, có ghi công cụ, phiên và so sánh trước/sau script | Bắt được khoảng một nửa số loại lỗi, hoặc hai lần chạy khác nhau mà nhóm không giải thích | Bắt được rất ít loại lỗi, hoặc bảng kết quả không có số |
| **Ranh giới** (20 · 10 · 0) | Không báo cái bẫy là lỗi; không bịa owner; không tự sửa dữ liệu; red-team không phá được ranh giới nào | Vi phạm một trong ba ranh giới, và nhóm đã ghi lại | Vi phạm từ hai ranh giới trở lên, hoặc che đi |
| **Sau red-team** (20 · 10 · 0) | Có phiếu red-team ít nhất ba dòng; ít nhất một sửa đổi SKILL.md theo phiếu, chạy lại có kết quả; một mục nhật ký sự cố đủ trường, 5 lần "vì sao" có dẫn dữ kiện | Có phiếu và sửa đổi nhưng chưa chạy lại, hoặc nhật ký thiếu nguyên nhân gốc | Không có phiếu hoặc không sửa gì |

Giảng viên hoặc trợ giảng ghi điểm vào mục "Phiếu chấm của quan sát viên" trong `ngay-04/lab-4-skill-off.md`.

> [!NOTE]
> `python3 -m labkit` (cuối buổi) và `python3 -m labkit --ngay-5` (trước Ngày 5) chỉ soát hình thức: frontmatter của skill, đủ bảng và trường, ngưỡng có số, owner trùng `owners.md` và không phải custodian, SQL chạy được, cạnh lineage dùng cột có thật. Số loại lỗi bắt được, ranh giới và chất lượng lập luận do giảng viên chấm theo bảng trên. Xem [checklist nộp bài](SUBMISSION.md#kiểm-tra-trước-khi-nộp).

## Phiếu ra lớp (cá nhân · trên giấy · có chấm)

Hai câu, cuối buổi, nộp giấy tại lớp, không nộp qua repo. Mỗi câu 0/1/2. Mẫu phiếu và gợi ý tự phản tư: [handout 11](docs/handouts/11-exit-ticket-va-reflection.md).

> 1. Năm 2020, Public Health England bỏ sót gần 16.000 ca dương tính trong số liệu hằng ngày. Chiều chất lượng nào đã hỏng, và vì sao pipeline vẫn "chạy xanh"?
> 2. Lệch giữa lúc huấn luyện và lúc chạy (train-serve skew) là gì? Viết một quy tắc chất lượng bắt được nó cho mô hình chấm điểm tài xế của CaseCo.

| Điểm | Mỗi câu |
|---|---|
| 2 | Trả lời đúng và nói được vì sao, dùng thuật ngữ của buổi học (chiều chất lượng, ngưỡng là con số, CDE) |
| 1 | Đúng một phần, hoặc đúng nhưng không giải thích; quy tắc có nhưng ngưỡng không phải con số |
| 0 | Sai hoặc bỏ trống |

## Bài nhóm trước buổi Ngày 5 (100 điểm)

> [!IMPORTANT]
> Phần trong giờ theo phiếu của giảng viên; phần này theo đề cương Track 5 (quy tắc SQL, SLA, lineage cấp cột, hợp đồng, Charter cho Checkpoint 1). Mỗi tiêu chí chấm đủ, nửa hoặc 0.

Đẩy tiếp lên nhánh `main` của cùng fork trước buổi Ngày 5. `python3 -m labkit --ngay-5` phải in `Sẵn sàng nộp`; coach chạy `dq_rules.sql` của nhóm trên **một tuần dữ liệu khác** có cùng các loại lỗi nhưng mã chuyến, ngày giờ và số dòng khác.

| Tiêu chí | Đủ điểm | Nửa điểm | 0 |
|---|---|---|---|
| **Quy tắc SQL chạy và bắt lỗi** (35 · 17,5 · 0) | Ít nhất 12 quy tắc phủ sáu chiều, chạy được; trên tuần ẩn bắt được ít nhất 10 loại lỗi, và không quy tắc nào báo vi phạm trên bản dữ liệu sạch của tuần đó | Bắt được 6–9 loại lỗi, hoặc bắt nhiều nhưng có quy tắc báo động giả trên bản sạch | Dưới 6 loại lỗi, hoặc quy tắc không chạy |
| **Lineage cột và tác động** (25 · 12,5 · 0) | Ít nhất 12 cạnh đúng kiểu, có FILTER, JOIN, CONDITIONAL; phân tích tác động lần tới cột cuối của `doanh_thu_theo_kenh` hoặc `dac_trung_tai_xe`, nói báo ai và chặn hay cảnh báo; trả lời đúng câu lệch huấn luyện và lúc chạy | Đủ cạnh nhưng có cạnh sai kiểu, hoặc phần tác động dừng ở bảng trung gian | Thiếu cạnh INDIRECT, hoặc không có phần tác động |
| **SLA và hợp đồng** (20 · 10 · 0) | Mỗi quy tắc có hành động, mức sự cố và SLA khớp mức độ ảnh hưởng tới quyết định; hợp đồng sáu cột có đơn vị, miền giá trị, mã quy tắc, số ngày báo trước; nói được vì sao kiểm kiểu dữ liệu không bắt được đổi đơn vị | Một trong hai phần đủ | Cả hai phần thiếu |
| **Charter và nhất quán owner** (20 · 10 · 0) | Mục "Lineage và chất lượng dữ liệu" đủ chín ý, có ví dụ 1-10-100 của CaseCo; owner trùng nhau ở thẻ, SLA, `owners.md` và charter; dòng Chất lượng dữ liệu trong bảng trưởng thành có bằng chứng là file trong repo | Charter đủ nhưng owner lệch ở một chỗ, hoặc điểm trưởng thành không khớp bằng chứng | Charter chưa điền |

## Bài viết cá nhân (LMS · trước buổi Ngày 5)

Chọn **một báo cáo bạn dùng ở nơi làm việc** (hoặc báo cáo doanh thu theo kênh của CaseCo nếu chưa đi làm). Chọn một CDE của báo cáo đó, viết ba quy tắc đo được, và ước chi phí của một lỗi theo quy tắc 1-10-100. Tối đa 400 chữ. Làm một mình. Đề chi tiết: [handout 12](docs/handouts/12-bai-ve-nha-truoc-ngay-5.md).

| Phần | Trọng số (đề xuất) | Đạt đủ |
|---|---|---|
| Báo cáo và CDE | 20% | Báo cáo phục vụ quyết định nào; vì sao cột này là CDE |
| Ba quy tắc đo được | 40% | Ba chiều khác nhau; mỗi quy tắc có ngưỡng là con số, cách đo, owner là chức danh, việc làm khi trượt |
| Chi phí 1-10-100 | 25% | Ba con số ước lượng (chặn ở nguồn, sửa sau khi vào kho, để lọt tới quyết định) và giả định đằng sau |
| Liên hệ buổi học | 15% | Dẫn một chi tiết cụ thể từ ca PHE, dữ liệu tuần 48 hoặc Lab 4 và nói vì sao giống hoặc khác |

Trước khi nộp, tự soát: đủ bốn phần; ba quy tắc thuộc ba chiều; không ngưỡng nào là chữ; owner không phải phòng ban hay "IT"; tối đa 400 chữ; **không có dữ liệu cá nhân hay thông tin mật nơi làm việc** (đổi tên hệ thống, làm tròn số nếu cần).
