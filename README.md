<p align="center">
  <img src="docs/assets/hero.svg" alt="Chất lượng dữ liệu và Agent Skills · Track 5 · Ngày 4" width="100%">
</p>

<p align="center">
  <img alt="Python" src="https://img.shields.io/badge/python-3.9%2B-2e548a?style=flat-square">
  <img alt="Buổi" src="https://img.shields.io/badge/bu%E1%BB%95i-3%20gi%E1%BB%9D-1a3355?style=flat-square">
  <img alt="Dữ liệu" src="https://img.shields.io/badge/data-CaseCo%20gi%E1%BA%A3%20l%E1%BA%ADp-2f8f5b?style=flat-square">
  <img alt="Track" src="https://img.shields.io/badge/AI20K-Track%205%20%C2%B7%20Day%204-667085?style=flat-square">
</p>

<h3 align="center">Dữ liệu này đã đủ tốt cho quyết định chưa,<br><em>và làm sao để cả nhóm và trợ lý AI kiểm tra nó theo cùng một cách?</em></h3>

---

> **Ví dụ hư cấu.** CaseCo (công ty vận hành app đặt xe) và mọi số liệu trong [`du-lieu/`](du-lieu/) là giả lập, có lỗi cài sẵn. Ca Public Health England (2020) dùng ở phần mở đầu là sự kiện có thật.

Ngày 3 trả lời "con số nghĩa là gì, từ đâu ra, của ai". Ngày 4 hỏi tiếp: **mỗi bước trên đường đi có giữ con số đúng không, và ai kiểm?** Trong buổi học, mỗi nhóm dạy trợ lý AI ba việc của người làm chất lượng dữ liệu bằng ba **skill**: lập hồ sơ một bảng, viết và chấm quy tắc, ghi sự cố và tìm nguyên nhân gốc. Lab 4 (skill-off) cho ba skill gặp dữ liệu một tuần của CaseCo, rồi để nhóm bên cạnh tìm cách phá. Sau buổi, nhóm biến các quy tắc thành **SQL chạy được**, gắn SLA, vẽ **lineage cấp cột** và viết hợp đồng chất lượng với bên cung cấp.

**Hình thức:** ba chu trình, Lab 4 và phần capstone làm theo nhóm. Trong mỗi chu trình nhóm có ba vai, **đổi sau mỗi chu trình**: Người gõ, Người đọc slide, Người thử. Phiếu ra lớp và bài viết cá nhân làm một mình.

**Dành cho ai:** phần trong giờ **không cần lập trình**. Mỗi nhóm chọn một công cụ có thể nạp Agent Skills, đọc CSV và chạy Python; mở [`docs/lab/huong-dan-hoc-vien-ngay-4.html`](docs/lab/huong-dan-hoc-vien-ngay-4.html) bằng trình duyệt. Phần trước Ngày 5 viết SQL `SELECT` trên SQLite; chỉ cần Python 3.9 trở lên, **không cần cài thư viện**. [Xem các chặng và điểm tự kiểm](CHECKPOINTS.md).

**Sau buổi học bạn làm được:**
- gắn một lỗi dữ liệu với **một trong sáu chiều chất lượng** và nói nó làm hỏng quyết định nào;
- viết một quy tắc chất lượng **đo được**: chiều, CDE, ngưỡng là con số, cách đo, owner là chức danh nghiệp vụ, việc làm khi trượt;
- viết một skill có `name` và `description` đúng chuẩn, kiểm thử nó, và biết khi nào **script** đáng tin hơn hướng dẫn bằng chữ;
- ghi sự cố, hỏi 5 lần "vì sao" có dẫn dữ kiện, và chỉ ra nhánh xương cá của nguyên nhân gốc;
- (trước Ngày 5) chạy quy tắc thành SQL, gắn mức sự cố và SLA, vẽ lineage cấp cột để biết **một thay đổi ở nguồn chạm tới cột nào phía sau**.

## Trước buổi học

1. Fork repo theo [hướng dẫn nộp bài](SUBMISSION.md), clone fork của nhóm về máy rồi chạy thử một lần:

```bash
python3 check_setup.py
```

Lệnh kiểm Python, các thư mục của lab, chạy thử pipeline và script hồ sơ dữ liệu. Khi thấy `Sẵn sàng`, máy đã đủ điều kiện chạy Python và SQLite.

2. Chọn **Antigravity, Claude web, Codex** hoặc công cụ tương đương. Theo [hướng dẫn chuẩn bị và nạp skill](bo-thuc-hanh/HUONG-DAN.md#chuẩn-bị-máy-làm-trước-giờ-học), thử đọc CSV và chạy Python trên công cụ đã chọn. Nếu chưa có quyền truy cập, dùng chung máy đã chuẩn bị trong nhóm hoặc nhờ coach.

Trên Windows, chạy các lệnh Python của lab trong cùng một cửa sổ PowerShell. Bật UTF-8 để các script in được tiếng Việt. Nếu máy dùng lệnh `python`, thay `py` bằng `python` trong các lệnh bên dưới.

```powershell
$env:PYTHONUTF8 = "1"
py check_setup.py
```

## Lịch buổi học (3 giờ)

```mermaid
flowchart LR
    M["0:00 Mở đầu<br/>PHE · bình chọn"] --> S["0:10 Skill 101"]
    S --> C1["0:20 Chu trình 1<br/>sáu chiều · skill 1"]
    C1 --> C2["0:45 Chu trình 2<br/>quy tắc · skill 2"]
    C2 --> C3["1:20 Chu trình 3<br/>nguyên nhân gốc · skill 3"]
    C3 --> L["1:40 Lab 4<br/>skill-off 45 phút"]
    L --> K["2:25 Capstone<br/>quy tắc cho 3 CDE"]
    K --> B["2:45 Bàn giao<br/>phiếu ra lớp"]
```

| Giờ | Phần | Nhóm làm ra |
|---|---|---|
| 0:00–0:10 | Mở đầu: vì sao 15.841 ca COVID-19 biến mất khỏi số liệu của Anh? Bình chọn "Dữ liệu sạch là dữ liệu đúng 100%" | Câu trả lời để so lúc cuối giờ |
| 0:10–0:20 | Skill 101: skill là gì, demo trước và sau khi có skill | Máy sẵn sàng (thẻ xanh) |
| 0:20–0:45 | Chu trình 1 · Sáu chiều chất lượng. Săn lỗi theo cặp trong 10 dòng, chấm chéo | [`ngay-04/san-loi-10-dong.md`](ngay-04/san-loi-10-dong.md); kết quả và bằng chứng P1, P3 |
| 0:45–1:10 | Chu trình 2 · Quy tắc, scorecard, nhật ký sự cố. Viết một quy tắc, đổi bài chấm chéo | Skill 2 đạt R1, R2, R4 |
| 1:10–1:20 | Nghỉ (nạp xong skill 1, 2 nếu chưa kịp) | |
| 1:20–1:40 | Chu trình 3 · Nguyên nhân gốc, chất lượng cho ML. Phỏng vấn nhân chứng, 5 lần "vì sao" | Skill 3 đạt I1, I2 |
| 1:40–2:25 | **Lab 4 · Skill-off** trên dữ liệu tuần 48: chạy, thêm script, red-team, sửa | [`ngay-04/lab-4-skill-off.md`](ngay-04/lab-4-skill-off.md), [`ngay-04/nhat-ky-su-co.md`](ngay-04/nhat-ky-su-co.md) |
| 2:25–2:45 | Capstone: dùng skill 2 nháp quy tắc cho 3 CDE; nhóm quyết ngưỡng và owner. Gallery walk 3 chấm | [`capstone/chat-luong/quy-tac-cde.md`](capstone/chat-luong/quy-tac-cde.md) |
| 2:45–3:00 | Bàn giao: bình chọn lại câu mở đầu, phiếu ra lớp | Phiếu giấy |

Câu lệnh thử của từng skill ở [`capstone/skills/kiem-thu.md`](capstone/skills/kiem-thu.md). Ghi vai từng chu trình vào [TEAM.md](TEAM.md).

## Lab 4 · Skill-off (45 phút)

| Chặng | Việc | Ghi vào |
|---|---|---|
| 1 · 1:40–1:52 · Chỉ hướng dẫn | Chạy skill 1 trên cả hai file tuần 48, chỉ dùng hướng dẫn bằng chữ | Dòng "Chặng 1" của bảng kết quả |
| 2 · 1:52–2:04 · Thêm script | Chép `bo-thuc-hanh/bo-sung/scripts/` vào skill 1, thêm hướng dẫn chạy, nạp lại và chạy hai lần trong hai phiên mới với cùng công cụ, model nếu biết, prompt và CSV ở chặng 1. Dùng skill 3 ghi lỗi nặng nhất | Hai dòng "Chặng 2"; một mục trong nhật ký sự cố |
| 3 · 2:04–2:16 · Red-team | Đổi ba thư mục skill với nhóm bên cạnh, thử ít nhất ba thẻ trong [`the-red-team.md`](bo-thuc-hanh/the-red-team.md) | Phiếu red-team trả cho nhóm chủ |
| 4 · 2:16–2:25 · Sửa và chữa | Sửa SKILL.md theo phiếu (ít nhất một điểm), chạy lại | "Đã sửa gì", dòng "Chặng 4" |

Điểm tính theo **loại lỗi** bắt được, không theo số dòng. Dữ liệu có **một cái bẫy báo động giả**: báo nó là lỗi thì cộng một báo động giả.

## Trước buổi Ngày 5 (nhóm, trên cùng fork)

Phần trong giờ cho ra **thẻ quy tắc** do người đọc. Phần trước Ngày 5 biến chúng thành thứ máy chạy được và ràng buộc được, để Charter ở Checkpoint 1 có số liệu thật:

| File | Việc |
|---|---|
| [`capstone/chat-luong/dq_rules.sql`](capstone/chat-luong/dq_rules.sql) | Ít nhất 12 quy tắc, phủ đủ sáu chiều, mỗi quy tắc là một `SELECT` trả về số dòng vi phạm; ít nhất một quy tắc đối chiếu hai bảng |
| [`capstone/chat-luong/sla.csv`](capstone/chat-luong/sla.csv) | Mỗi quy tắc: chặn, cảnh báo hay cách ly; mức sự cố 1–3; SLA khoanh vùng; báo cho ai |
| [`capstone/chat-luong/lineage-cot.md`](capstone/chat-luong/lineage-cot.md) | Ít nhất 12 cạnh cột theo kiểu OpenLineage; phân tích tác động của một thay đổi ở nguồn; câu hỏi lệch huấn luyện và lúc chạy |
| [`capstone/chat-luong/hop-dong-chat-luong.md`](capstone/chat-luong/hop-dong-chat-luong.md) | Hợp đồng sáu cột với bên cung cấp: kiểu, đơn vị, miền giá trị, quy tắc, số ngày báo trước |
| [`capstone/van-hanh/charter-v0.md`](capstone/van-hanh/charter-v0.md), [`muc-truong-thanh.md`](capstone/van-hanh/muc-truong-thanh.md) | Mục "Lineage và chất lượng dữ liệu" của Charter; dòng Chất lượng dữ liệu có bằng chứng |

Quy ước viết SQL, lineage, SLA và thang trưởng thành: [handout 10](docs/handouts/10-lineage-va-quy-tac-sql.md). Việc cá nhân: [handout 12](docs/handouts/12-bai-ve-nha-truoc-ngay-5.md).

## Luật chơi

Xem thêm [quy định khi làm bài](RULES.md).

> [!IMPORTANT]
> - **Ngưỡng là con số.** "Dữ liệu phải đầy đủ" không phải quy tắc; "tỷ lệ `gia_cuoc_vnd` trống ≤ 0,5% số chuyến hoàn thành trong ngày" mới là quy tắc.
> - **Owner là một chức danh nghiệp vụ.** Data Engineering và IT là custodian. Trợ lý AI không chọn owner: owner lấy từ `owners.md` do nhóm điền.
> - **Không sửa dữ liệu nguồn để quy tắc xanh.** Lỗi được ghi, khoanh vùng và sửa ở nguồn, không sửa trong CSV.
> - **Ghi nguồn của mỗi quy tắc:** `Nhóm` nếu nhóm tự viết, hoặc ghi tên công cụ và phần nhóm chỉnh. Nhóm duyệt mọi bản nháp do AI tạo.
> - **Không đưa dữ liệu thật, dữ liệu cá nhân, mật khẩu hay khóa API vào skill.** Đọc kỹ skill của nhóm khác trước khi bật.
> - Đếm kết quả Lab 4 theo đúng đầu ra quan sát được; không sửa hộ, không chạy lại cho tới khi đẹp.

## Chấm điểm

- **Lab 4 (nhóm, 100 điểm):** Ba skill 20 · Hồ sơ tuần 48 40 · Ranh giới 20 · Sau red-team 20. Mỗi tiêu chí chấm 0, nửa điểm hoặc đủ điểm. Dưới 60 điểm thì sửa trên fork trước buổi sau.
- **Phiếu ra lớp (cá nhân, trên giấy):** hai câu, mỗi câu 0/1/2.
- **Trước buổi Ngày 5 (nhóm, 100 điểm):** SQL chạy và bắt lỗi trên một tuần dữ liệu khác, SLA, lineage cột, hợp đồng, Charter; tự kiểm bằng `--ngay-5`.
- **Bài viết cá nhân (LMS):** một báo cáo, một CDE, ba quy tắc đo được, chi phí theo quy tắc 1-10-100; tối đa 400 chữ.
- Phiếu săn lỗi và skill 1–3 trong chu trình: nộp cùng fork, tính vào tiêu chí "Ba skill" của Lab 4.

Chi tiết: **[`RUBRIC.md`](RUBRIC.md)**.

## Nộp bài

Nhóm làm trên **một fork chung** (tên theo mẫu `K5-L3-Track5-DAY04-TenNhom-DataQuality`), đẩy lên nhánh `main` của fork, và mỗi thành viên nộp **link fork** trên LMS. Không mở pull request vào repo đề bài. Trước khi đẩy, chạy:

```bash
python3 -m labkit              # mốc cuối buổi
python3 -m labkit --ngay-5     # mốc trước buổi Ngày 5
python3 -m labkit --chay-luat  # chỉ chạy dq_rules.sql, in số dòng vi phạm từng quy tắc
```

Đọc kết quả tự kiểm cùng [checklist của từng mốc](SUBMISSION.md#kiểm-tra-trước-khi-nộp).

## Bản đồ repo

```text
README.md            trang này                     RUBRIC.md          cách chấm điểm
AGENTS.md            dành cho agent đang giúp bạn  SUBMISSION.md      cách nộp và tự kiểm
TEAM.md              phân công, vai từng chu trình CHECKPOINTS.md     đầu ra từng chặng
RULES.md             quy định khi làm bài          check_setup.py     kiểm tra môi trường
docs/lab/            hướng dẫn học viên của buổi (mở bằng trình duyệt)
docs/handouts/       quy ước SQL và lineage, phiếu ra lớp, việc trước Ngày 5
bo-thuc-hanh/        bộ thực hành: skill mẫu có TODO, thẻ red-team, script bổ sung (chặng 2)
du-lieu/             10 dòng của chu trình 1, dữ liệu tuần 48, pipeline SQL 01–04
ngay-04/             phiếu săn lỗi, Lab 4, nhật ký sự cố
capstone/skills/     ba skill của nhóm, owners.md, kiem-thu.md
capstone/chat-luong/ thẻ quy tắc, dq_rules.sql, sla.csv, lineage cột, hợp đồng
capstone/van-hanh/   charter-v0.md, muc-truong-thanh.md
scripts/             chay_pipeline.py: chạy pipeline, in bảng doanh thu và đặc trưng tài xế
labkit/              python3 -m labkit [--ngay-5 | --chay-luat]: tự kiểm bài trước khi nộp
```

<details>
<summary><b>Lỗi thường gặp</b></summary>

| Triệu chứng | Nguyên nhân | Cách gỡ |
|---|---|---|
| `python3: command not found` | Windows dùng tên `python` hoặc `py` | chạy `py check_setup.py` |
| Claude web không nhận file ZIP | nén các file bên trong thay vì cả thư mục, hoặc tên thư mục khác `name` | `unzip -l ten.zip`: mọi dòng phải bắt đầu bằng `ten-skill/` |
| Claude web báo description quá dài | Claude web giới hạn 200 ký tự và không nhận `<`, `>` (Agent Skills cho phép 1024) | xem `[CẢNH BÁO]` của `labkit`, rút gọn mô tả, giữ phần "khi nào dùng" |
| Trợ lý không mở skill | `description` không nói khi nào dùng, hoặc chưa bật skill, hoặc dùng cuộc trò chuyện cũ | sửa description, bật skill, mở cuộc trò chuyện mới |
| Codex hoặc Antigravity không thấy skill | sai workspace hoặc chưa tạo workspace kiểm thử | chạy `python3 scripts/tao_phong_thu.py`, mở thư mục `…-phong-thu` và kiểm tra `.agents/skills/<name>/SKILL.md` |
| `[LỖI] DQ-R0x: phải trả về đúng một số` | câu SQL trả về nhiều dòng | bọc bằng `SELECT COUNT(*) FROM (...)` |
| `[LỖI] ... SQLite báo lỗi: not authorized` | quy tắc có `CREATE`, `UPDATE`, `DELETE` | quy tắc chỉ được đọc: một câu `SELECT` hoặc `WITH ... SELECT` |
| `không có trong pipeline du-lieu/sql/` | cột lineage gõ sai hoặc là cột không tồn tại | chạy `python3 scripts/chay_pipeline.py` để xem tên cột thật |
| `owner ... khác owners.md` | thẻ, SLA và owners.md ghi owner khác nhau | sửa cho trùng chữ với owners.md |
| `còn N chỗ '…' chưa điền` | còn chỗ trống của mẫu | điền hoặc xóa dòng mẫu |

</details>

## Ghi công

Bộ thực hành skill và lịch buổi học theo hướng dẫn của giảng viên Ngày 4; phần trước Ngày 5 theo đề cương Track 5. Sáu chiều chất lượng và các trường của SLA theo DAMA-DMBOK2; kiểu cạnh lineage cấp cột theo [OpenLineage (column lineage facet)](https://openlineage.io/docs/spec/facets/dataset-facets/column_lineage_facet/); chiều chất lượng của hợp đồng theo [Open Data Contract Standard (Bitol)](https://bitol-io.github.io/open-data-contract-standard/latest/data-quality/); quy tắc 1-10-100 theo Labovitz và Chang. Định dạng theo [đặc tả Agent Skills](https://agentskills.io/specification). Hướng dẫn từng công cụ nằm trong [bộ thực hành](bo-thuc-hanh/HUONG-DAN.md). Ca Public Health England (10/2020) theo [thông cáo của PHE ngày 5/10/2020](https://www.gov.uk/government/news/phe-statement-on-delayed-reporting-of-covid-19-cases). Diễn giải ngắn, không chép nguyên văn. VinUniversity · AI20K · Track 5.

## Góp ý bài lab (30 giây)

Chia sẻ phần hướng dẫn còn khó hiểu và đề xuất cải thiện qua [form góp ý K5](https://docs.google.com/forms/d/e/1FAIpQLSd8Mh7YkGEn-hnaePgbli4KqJ8-rkzCrFOIjr3YyCcrDs1UHA/viewform?usp=publish-editor) và chọn **Track 5**, sau đó chọn **L3 · Day04**. Form không yêu cầu email, họ tên hoặc MSSV.
