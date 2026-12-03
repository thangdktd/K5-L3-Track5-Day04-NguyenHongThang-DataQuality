# Nộp bài · Track 5 · Day 04

## Tình trạng hồ sơ fork thangdktd

Mục này ghi tình trạng thực tế của fork. Các yêu cầu chính thức bên dưới được giữ nguyên. **Chưa sẵn sàng nộp:** labkit còn thiếu I1 và học viên chưa xác nhận đầy đủ TEAM/phê duyệt bản hỗ trợ AI.

- **Fork để nộp LMS:** [thangdktd/K5-L3-Track5-Day04-NguyenHongThang-DataQuality](https://github.com/thangdktd/K5-L3-Track5-Day04-NguyenHongThang-DataQuality).
- **Nhánh bài nộp:** main. Học viên đã cho phép commit/push; kiểm tra commit mới nhất trên fork sau khi đồng bộ. Push không đồng nghĩa đã nộp LMS.
- **Hình thức và người nộp:** Cá nhân @thangdktd, đã được học viên xác nhận. Đóng góp và phần tự phản tư gợi ý tại [TEAM.md](TEAM.md); không tự gán vai trên lớp từ ngày khác.
- **Nguồn AI:** Codex hỗ trợ soạn và kiểm thử, được ghi tại các file. Không khai đã được học viên duyệt, đã chấm chéo hoặc đã red-team liên nhóm khi chưa có bằng chứng.

### Kết quả tự kiểm thực tế

| Hạng mục | Kết quả và giới hạn |
|---|---|
| Setup trên WSL Ubuntu có sẵn | PASS, check_setup.py in Sẵn sàng với Python 3.14.4; Python Windows mặc định từng lỗi encoding child isolated |
| Ba skill | Đủ name/description, sáu chiều/bảng kiểm/mức độ; đã có phiên thử thật |
| Lab 4 | Giữ baseline đọc mẫu; cặp bổ sung cùng model/effort/CSV/script/24 giờ có stdout giống byte; chặng 4 đã chạy |
| SQL, SLA và thẻ | 18 rule phủ sáu chiều, có đối chiếu hai bảng, chạy được bằng py -m labkit --chay-luat; ID/Owner/SLA nhất quán |
| Lineage, hợp đồng, Charter | Có 26 cạnh, impact/train-serve, hợp đồng sáu cột và mục Charter; các quyết định mới vẫn là đề xuất |
| py -m labkit | Chưa đạt, chỉ còn báo thiếu kết quả I1 |
| py -m labkit --ngay-5 | Chưa đạt do I1; R08/R14/R15/R16 bằng 0 là cảnh báo đã có giải thích, không tự coi là SQL hỏng |
| Kiểm thử hành vi | P4b và R4b còn FAIL; P1 giữ một số nghi vấn, chưa đủ căn cứ kết luận chín lỗi chắc chắn |
| git diff --check | PASS; không phải xác nhận đã commit hoặc đã nộp |

Chi tiết: [kiểm thử skill](capstone/skills/kiem-thu.md), [Lab 4](ngay-04/lab-4-skill-off.md), [nhật ký](ngay-04/nhat-ky-su-co.md), [so sánh cặp bổ sung](evidence/skill-tests/20261203T215051382100+0700/comparison.json). Kết quả P4/Owner FAIL vẫn giữ trong evidence. Không mở lại vòng tối ưu model.

### Các mục học viên cần hoàn tất

| Mục | Nội dung cần cung cấp hoặc duyệt |
|---|---|
| I1 | Chưa thực hiện, học viên đã xác nhận. Thiếu bốn dữ kiện nhân chứng về số điện thoại +84 từ chu trình 3. Đã bổ sung kịch bản giả lập tham khảo từ congcoderht có dẫn nguồn trong kiem-thu.md; chưa có lượt thử I1 chính thức của hồ sơ này. Không có kết quả Đạt/Trượt chính thức; cần bổ sung dữ kiện lớp nếu giảng viên yêu cầu |
| TEAM | Đã xác nhận nộp cá nhân @thangdktd. Còn xác nhận vai thực tế, phần trực tiếp chỉnh sửa, đoạn điều học được gợi ý và phạm vi duyệt bản AI |
| Quyết định nghiệp vụ | Duyệt hoặc sửa ngưỡng sàng lọc 5000 VND, trễ 24 giờ, SLA mức 1/2/3 là 4/24/72 giờ, hành động từng rule, thời hạn báo trước 14 ngày, scope settlement/khuyến mãi/hoàn tiền |
| Vai trò còn thiếu | Phối hợp Steward FK tài xế với miền master và Owner chương trình DQ chung; Owner bảng hiện lấy từ nguồn đã đối chiếu |
| Hoạt động và bài cá nhân | Xác nhận chấm chéo/liên nhóm nếu thực sự có; tự viết/nộp bài cá nhân và phiếu ra lớp theo yêu cầu lớp |

### Hoàn tất nộp khi đủ điều kiện

1. Giữ I1 là chưa thực hiện theo xác nhận học viên. Nếu cần nộp hồ sơ còn thiếu, báo rõ mục này và xin hướng dẫn giảng viên; nếu có dữ kiện sau thì chạy phiên mới, không hồi tố kết quả. Xác nhận TEAM và bản AI được phép dùng.
2. Chạy lại checker đúng mốc. Chỉ ghi Sẵn sàng nộp khi có output thực tế và xem riêng các FAIL nội dung theo rubric.
3. Review các file bài tập trong capstone/, ngay-04/, TEAM.md, SUBMISSION.md và những evidence được dẫn. Giữ CSV, pipeline, labkit, scripts chính thức và skill mẫu nguyên bản.
4. Chỉ stage/commit/push sau khi học viên cho phép. Stage theo danh sách file; giữ AGENTS.md và các công cụ chính thức nguyên bản. Không nộp phòng thử/preview/repo tham chiếu/cache.
5. Sau khi push main, mở fork kiểm tra đúng commit và đủ file; mỗi thành viên tự gửi link fork trên LMS. Không mở PR vào repo giảng viên. Nộp LMS do học viên thực hiện; không khai đã nộp chỉ dựa vào việc push.

## Bài nhóm

Mỗi nhóm làm bài trên **một fork chung** của [repo đề bài](https://github.com/VinUni-AI20k/K5-L3-Track5-Day04-DataQuality) và nộp **link fork** trên LMS. Không mở pull request vào repo đề bài: repo đó là của chương trình. Bài được chấm là nhánh `main` của fork tại commit cuối cùng trước mỗi mốc.

Các mốc dưới đây theo lịch lớp, giờ Việt Nam (UTC+7).

| Mốc | Nộp gì | Chấm |
|---|---|---|
| **Cuối buổi** | Ba skill, `owners.md`, `kiem-thu.md`, phiếu săn lỗi, Lab 4, nhật ký sự cố, thẻ quy tắc cho ba CDE (bảng dưới) | 100 điểm theo [phiếu chấm Lab 4](RUBRIC.md#lab-4--skill-off-nhóm--100-điểm). Dưới 60 điểm thì sửa trên fork trước buổi sau |
| **Trước buổi Ngày 5** | Thêm `dq_rules.sql`, `sla.csv`, `lineage-cot.md`, `hop-dong-chat-luong.md`; mục "Lineage và chất lượng dữ liệu" trong charter; dòng Chất lượng dữ liệu trong bảng trưởng thành | [100 điểm, có chạy trên tuần ẩn](RUBRIC.md#bài-nhóm-trước-buổi-ngày-5-100-điểm) |

1. Một người trong nhóm bấm **Fork** trên GitHub rồi thêm các thành viên còn lại làm collaborator của fork (Settings → Collaborators). Đặt tên fork theo mẫu `K5-L3-Track5-DAY04-TenNhom-DataQuality`, ví dụ `K5-L3-Track5-DAY04-NhomSaoMai-DataQuality`. Tên nhóm viết liền, không dấu, không khoảng trắng. [Quy ước chung về repo và bài nộp](https://docs.google.com/document/d/1B8_fm3z2rF3puF3ehDucY5ZThoDqWEu2QV7tPaaq13g/edit).
2. Clone **fork của nhóm** về máy và chạy `python3 check_setup.py` (chỉ cần Python 3.9 trở lên, không cài thư viện).
3. Trong giờ, sửa skill **trong repo** (`capstone/skills/`), rồi [nạp vào công cụ nhóm chọn](bo-thuc-hanh/HUONG-DAN.md#nạp-skill-theo-công-cụ). Bản trong `capstone/skills/` là bản được chấm. Sau mỗi lần sửa, nạp lại bản mới để kiểm thử.
4. Điền [mẫu phân công](TEAM.md), chỉ dùng tên GitHub.
5. Làm theo [checklist đúng mốc](#kiểm-tra-trước-khi-nộp). Commit và đẩy lên nhánh `main` của fork, rồi mở fork trên GitHub để kiểm tra đủ tệp và đúng nội dung mới nhất. Không commit ZIP. Workspace kiểm thử `…-phong-thu` nằm ngoài repo, không cần nộp.

| File | Mốc | Nội dung |
|---|---|---|
| `capstone/skills/caseco-dq-profile/SKILL.md` (+ `scripts/profile.py` từ chặng 2) | Cuối buổi | Skill hồ sơ: bảng sáu câu hỏi, không tự sửa dữ liệu |
| `capstone/skills/caseco-dq-rule/SKILL.md`, `references/owners.md` | Cuối buổi | Skill quy tắc: bảng kiểm 6 mục; owner, steward, custodian của 5 CDE |
| `capstone/skills/caseco-dq-incident/SKILL.md` | Cuối buổi | Skill sự cố: 3 mức độ có SLA khoanh vùng là số giờ |
| `capstone/skills/kiem-thu.md` | Cuối buổi | 11 bài kiểm thử, ghi kết quả kèm bằng chứng. Với P1/P3, ghi rõ nếu không quan sát được việc kích hoạt |
| `ngay-04/san-loi-10-dong.md` | Cuối buổi | 10 dòng, mỗi dòng Lỗi/Nghi vấn/Sạch, chiều, bằng chứng |
| `ngay-04/lab-4-skill-off.md` | Cuối buổi | 4 lần chạy có số và bằng chứng, thông tin công cụ, mã sự cố, phiếu red-team, sửa đổi, kết luận |
| `ngay-04/nhat-ky-su-co.md` | Cuối buổi | Ít nhất một sự cố đủ trường, 5 lần "vì sao" có dẫn dữ kiện |
| `capstone/chat-luong/quy-tac-cde.md` | Cuối buổi: ≥2 thẻ cho mỗi CDE. Ngày 5: ≥12 thẻ | Thẻ quy tắc: chiều, ngưỡng số, owner, khi trượt, nguồn |
| `capstone/chat-luong/dq_rules.sql` | Ngày 5 | Mỗi thẻ một câu SELECT cùng mã, theo [quy ước SQL](docs/handouts/10-lineage-va-quy-tac-sql.md#1-viết-quy-tắc-thành-sql) |
| `capstone/chat-luong/sla.csv` | Ngày 5 | Mỗi quy tắc một dòng: hành động, mức, owner, SLA giờ, báo cho |
| `capstone/chat-luong/lineage-cot.md` | Ngày 5 | ≥12 cạnh cột, phân tích tác động, chất lượng cho mô hình |
| `capstone/chat-luong/hop-dong-chat-luong.md` | Ngày 5 | Hợp đồng sáu cột với bên cung cấp |
| `capstone/van-hanh/charter-v0.md`, `muc-truong-thanh.md` | Ngày 5 | Mục "Lineage và chất lượng dữ liệu"; dòng Chất lượng dữ liệu có bằng chứng |

## Kiểm tra trước khi nộp

**Cuối buổi**

- Ba thư mục skill có `SKILL.md` không còn `TODO`; `name` trùng tên thư mục; `description` tối đa 1.024 ký tự theo Agent Skills và nói khi nào dùng. Công cụ được chọn có thể yêu cầu mô tả ngắn hơn khi nạp.
- `scripts/profile.py` đã chép vào skill hồ sơ và SKILL.md có dòng hướng dẫn trợ lý chạy nó.
- Lab 4: bốn dòng kết quả có số, phiên chạy, cách gọi skill và bằng chứng; mã sự cố có trong nhật ký; ít nhất ba dòng red-team; ít nhất một sửa đổi; dòng Kết luận.
- Thẻ quy tắc: mỗi CDE ít nhất hai thẻ, owner chép đúng chữ từ `owners.md`. Ghi nguồn là `Nhóm` hoặc tên công cụ và phần nhóm chỉnh, nếu có.
- Chạy tự kiểm từ gốc repo:

```bash
python3 -m labkit
```

**Trước buổi Ngày 5**

- Chạy riêng các quy tắc để xem số vi phạm trên tuần 48. Quy tắc nào ra 0 thì xem lại: có thể nó đang sai, hoặc bắt một loại lỗi tuần này không có.

```bash
python3 -m labkit --chay-luat
```

- Quy tắc không nhắc tới mã chuyến, mã thanh toán hay ngày cụ thể của tuần 48.
- `sla.csv`, thẻ và `owners.md` ghi owner giống hệt nhau; mỗi mã quy tắc có đúng một dòng SLA.
- Lineage dùng tên cột in ra bởi `python3 scripts/chay_pipeline.py`.
- Chạy tự kiểm ở mốc Ngày 5:

```bash
python3 -m labkit --ngay-5
```

Trên Windows, bật UTF-8 theo [phần chuẩn bị](README.md#trước-buổi-học), rồi thay `python3` bằng `py` hoặc `python` (ví dụ `py -m labkit --ngay-5`). Lệnh tự kiểm giúp phát hiện lỗi hình thức. Giảng viên chấm nội dung theo [rubric](RUBRIC.md).

Mỗi thành viên tự gửi **cùng link fork của nhóm** (dạng `https://github.com/<tên-github>/K5-L3-Track5-DAY04-TenNhom-DataQuality`) từ tài khoản LMS của mình ở mục nộp bài do giảng viên hoặc Key Coach thông báo. Repo đề bài là công khai và fork của nhóm cũng hiển thị công khai. Dùng tên GitHub trong `TEAM.md` và chỉ đẩy nội dung của tình huống giả lập. Nếu lớp yêu cầu bài nộp riêng tư, hỏi Key Coach về cách nộp trước khi đưa bài lên GitHub. [Quyền hiển thị của fork](https://docs.github.com/en/pull-requests/reference/forks#visibility-of-forks). Commit đẩy sau mốc không được tính cho mốc đó, trừ khi giảng viên cho phép.

## Bài cá nhân

- **Phiếu ra lớp:** hai câu trên giấy, cuối buổi, nộp tại lớp. [Tiêu chí chấm](RUBRIC.md#phiếu-ra-lớp-cá-nhân--trên-giấy--có-chấm).
- **Bài viết cá nhân:** tối đa 400 chữ, nộp trên LMS trước buổi Ngày 5. Đề và tiêu chí: [RUBRIC](RUBRIC.md#bài-viết-cá-nhân-lms--trước-buổi-ngày-5), [handout 12](docs/handouts/12-bai-ve-nha-truoc-ngay-5.md).
