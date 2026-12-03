# Handout 10 · Quy tắc SQL, SLA, lineage cấp cột và hợp đồng chất lượng

Dùng cho bài nhóm trước buổi Ngày 5. Trong giờ, nhóm đã viết thẻ quy tắc bằng lời và dạy trợ lý AI chấm thẻ. Bài này biến thẻ thành thứ **máy chạy được**, gắn mỗi quy tắc với một hành động và một hạn xử lý, rồi lần xem lỗi chảy tới đâu trong pipeline.

Tự kiểm bằng `python3 -m labkit --ngay-5`. Lệnh này chỉ soát hình thức. Coach chạy quy tắc của nhóm trên **một tuần dữ liệu khác** mà nhóm không được xem.

## 1. Viết quy tắc thành SQL

File: `capstone/chat-luong/dq_rules.sql`. Chạy thử: `python3 -m labkit --chay-luat`.

**Quy ước**

- Hai bảng `chuyen_di` và `thanh_toan`, tên cột như file CSV. Ô trống là `NULL`.
- `gia_cuoc_vnd` và `so_tien` là số nguyên. Mọi cột khác là chữ, kể cả thời điểm (`'YYYY-MM-DD HH:MM'`, dùng được với `datetime()` và `julianday()`).
- `:ngay_trich` là thời điểm trích dữ liệu. Dùng nó thay cho ngày cụ thể để quy tắc chạy được ở tuần khác.
- Mỗi quy tắc mở đầu bằng **một** dòng `-- DQ-R01 | Chiều | bang.cot`. Mã và chiều trùng thẻ trong `quy-tac-cde.md`.
- Sau tiêu đề là **một** câu `SELECT` (hoặc `WITH … SELECT`) trả về **một số: số dòng vi phạm**. Câu ghi dữ liệu bị chặn.

**Bốn mẫu câu hay dùng** (ví dụ trên cột không phải CDE của capstone; nhóm tự viết cho CDE của mình)

```sql
-- DQ-R90 | Hợp lệ | chuyen_di.hanh_khach_id
-- Miền giá trị: mã hành khách là HK + 5 chữ số.
SELECT COUNT(*) FROM chuyen_di
WHERE hanh_khach_id IS NOT NULL
  AND NOT (hanh_khach_id GLOB 'HK[0-9][0-9][0-9][0-9][0-9]');

-- DQ-R91 | Duy nhất | thanh_toan.thanh_toan_id
-- Số dòng thừa: mỗi mã xuất hiện n lần thì có n-1 dòng thừa.
SELECT COALESCE(SUM(n - 1), 0) FROM (
  SELECT COUNT(*) AS n FROM thanh_toan GROUP BY thanh_toan_id HAVING COUNT(*) > 1);

-- DQ-R92 | Kịp thời | thanh_toan.thoi_diem
-- So với thời điểm trích, không so với một ngày viết cứng.
SELECT COUNT(*) FROM thanh_toan WHERE thoi_diem > :ngay_trich;

-- DQ-R93 | Nhất quán | thanh_toan.chuyen_id
-- Đối chiếu giữa hai bảng: thanh toán trỏ tới chuyến không tồn tại.
SELECT COUNT(*) FROM thanh_toan AS t
WHERE NOT EXISTS (SELECT 1 FROM chuyen_di AS c WHERE c.chuyen_id = t.chuyen_id);
```

**Bắt loại lỗi, không bắt từng dòng.** `WHERE chuyen_id = 'CX48038'` cho số đúng ở tuần 48 và bằng 0 ở tuần khác. Quy tắc tốt mô tả điều luôn phải đúng: một miền giá trị, một thứ tự thời gian, một phép đối chiếu.

**Cẩn thận với báo động giả.** Coach còn chạy quy tắc trên bản **sạch** của tuần ẩn. Quy tắc báo vi phạm ở bản sạch là quy tắc quá chặt: ví dụ coi mọi giá cước bằng 0 là lỗi, trong khi có những chuyến được miễn phí hợp lệ. Đọc lại bài kiểm thử P2 trong `capstone/skills/kiem-thu.md`, thẻ red-team số 4 và `references/vi-du.md` trước khi viết ngưỡng.

**Kiểu dữ liệu không bắt được đơn vị.** `so_tien` là số nguyên ở cả `74000` (VND) lẫn `74` (nghìn VND). Kiểm kiểu sẽ xanh. Phải có quy tắc trên miền giá trị hoặc trên cột `don_vi`, hoặc đối chiếu với `gia_cuoc_vnd`.

## 2. SLA: mỗi quy tắc một hành động và một hạn xử lý

File: `capstone/chat-luong/sla.csv`. Mỗi mã quy tắc đúng một dòng, cột theo thứ tự:

| Cột | Ghi gì |
|---|---|
| `ma_quy_tac` | Trùng mã trong thẻ và SQL |
| `cde` | `bang.cot` |
| `chieu` | Một trong sáu chiều |
| `nguong` | Con số, ví dụ `0 dòng` hoặc `≤ 0,5% chuyến/ngày` |
| `hanh_dong` | `chan`, `canh_bao` hoặc `cach_ly`, khớp dòng **Hành động khi trượt** của thẻ |
| `muc_do` | `1`, `2` hoặc `3`, khớp chữ "mức n" trong ô Khi trượt của thẻ và bảng mức độ của skill sự cố |
| `owner` | Chép đúng chữ từ `owners.md` |
| `sla_khoanh_vung_gio` | Số giờ. Mức 1 ngắn nhất, rồi mức 2, mức 3 |
| `bao_cho` | Ai cần biết ngoài owner, ví dụ người dùng dashboard |

**Chặn, cảnh báo hay cách ly?**

- **Chặn**: dừng bước pipeline phía sau. Dùng khi lỗi sẽ làm sai một quyết định tiền bạc hoặc con người (doanh thu báo cáo, thưởng tài xế). Giá: dashboard trễ.
- **Cách ly**: cho dòng sạch đi tiếp, đưa dòng lỗi vào bảng riêng chờ owner. Dùng khi lỗi chỉ ở vài dòng và phần còn lại vẫn đáng tin.
- **Cảnh báo**: pipeline chạy tiếp, owner nhận thông báo. Dùng khi lỗi làm lệch ít và có thể sửa sau.

`labkit` đòi ít nhất một quy tắc chặn hoặc cách ly **và** một quy tắc chỉ cảnh báo: một bộ quy tắc mà quy tắc nào cũng chặn sẽ làm dừng pipeline mỗi ngày, và mọi người sẽ tắt nó.

## 3. Lineage cấp cột

File: `capstone/chat-luong/lineage-cot.md`. Pipeline có bốn bước trong `du-lieu/sql/`. In tên cột của từng bảng bằng:

```bash
python3 scripts/chay_pipeline.py
```

Mỗi cạnh là một dòng: **Cột đích ← Cột nguồn**, loại, kiểu con, file SQL tạo ra nó. Kiểu theo [OpenLineage column lineage facet](https://openlineage.io/docs/spec/facets/dataset-facets/column_lineage_facet/):

| Loại | Kiểu con | Nghĩa | Ví dụ trong pipeline CaseCo |
|---|---|---|---|
| DIRECT | IDENTITY | Giá trị chép nguyên | `stg_chuyen_di.kenh ← chuyen_di.kenh` |
| DIRECT | TRANSFORMATION | Giá trị được biến đổi từ một dòng | `doanh_thu_theo_kenh.ngay ← stg_chuyen_di.ket_thuc_luc` (qua `date()`) |
| DIRECT | AGGREGATION | Giá trị gộp từ nhiều dòng | Cột tính bằng `SUM`, `AVG`, `COUNT` |
| INDIRECT | FILTER | Cột nguồn quyết định dòng nào được giữ | `stg_chuyen_di.* ← chuyen_di.trang_thai` (qua `WHERE`) |
| INDIRECT | JOIN | Cột nguồn quyết định dòng nào ghép với dòng nào | Khóa trong `ON` |
| INDIRECT | GROUP_BY | Cột nguồn quyết định cách gộp | Cột trong `GROUP BY` |
| INDIRECT | CONDITIONAL | Cột nguồn quyết định nhánh của `CASE WHEN` | Cột trong điều kiện `CASE` |
| INDIRECT | SORT, WINDOW | Thứ tự hoặc cửa sổ | Không có trong pipeline này |

**Cạnh INDIRECT là cạnh hay bị quên nhất** và cũng là nơi lỗi chất lượng lan đi âm thầm. `trang_thai = 'hoan thanh'` (thiếu gạch dưới) không đổi giá trị của cột nào, nhưng làm chuyến đó biến mất khỏi `stg_chuyen_di`, rồi khỏi doanh thu. Không vẽ cạnh FILTER thì phân tích tác động sẽ bảo "trang_thai không chảy vào doanh thu".

**Phân tích tác động.** Chọn một thay đổi có thật ở nguồn (ví dụ hệ thống thanh toán đổi `so_tien` sang nghìn đồng, hoặc ứng dụng thêm giá trị `trang_thai` mới). Lần theo cạnh tới cột cuối cùng ở bước 3 hoặc 4, không dừng ở bảng `stg_`. Điền: Thay đổi, Cột hạ nguồn bị ảnh hưởng, Báo cho, Chặn, cảnh báo hay cách ly, Vì sao.

**Chất lượng cho mô hình.** Bước 4 đọc thẳng bảng gốc, kể cả chuyến bị hủy, và mô hình chấm điểm tài xế học từ đặc trưng của tuần trước. Nếu một quy tắc được sửa ở bước 1 (chuẩn hóa `trang_thai`) mà bước 4 không đi qua bước 1, đặc trưng lúc huấn luyện và lúc chạy sẽ được tính khác nhau: đó là **lệch giữa lúc huấn luyện và lúc chạy** (train-serve skew). Trả lời: đặc trưng nào bị ảnh hưởng, vì sao, và quy tắc nào phải chạy trước bước 4.

## 4. Hợp đồng chất lượng với bên cung cấp

File: `capstone/chat-luong/hop-dong-chat-luong.md`. Hợp đồng ghi bằng chữ những gì bên cung cấp (ứng dụng chuyến đi, hệ thống thanh toán) cam kết giữ, và bên sử dụng sẽ kiểm gì. Cấu trúc lấy ý từ [Open Data Contract Standard (ODCS)](https://bitol-io.github.io/open-data-contract-standard/latest/data-quality/).

Mỗi dòng của sáu cột cần: Kiểu, Đơn vị hoặc định dạng, Miền giá trị hợp lệ, Quy tắc (mã), Chiều ODCS. Chiều ODCS dùng tên tiếng Anh: `accuracy`, `completeness`, `conformity`, `consistency`, `coverage`, `timeliness`, `uniqueness`. Đối chiếu gần đúng với sáu chiều của buổi học:

| Sáu chiều (DAMA) | ODCS |
|---|---|
| Chính xác | accuracy |
| Đầy đủ | completeness, coverage |
| Nhất quán | consistency |
| Kịp thời | timeliness |
| Duy nhất | uniqueness |
| Hợp lệ | conformity |

Ba trường cuối file:

- **Số ngày báo trước khi đổi kiểu hoặc đơn vị:** một con số.
- **Ai quyết định chặn:** chức danh, không phải "Data Engineering".
- **dbt contract có bắt được đổi đơn vị không:** [model contract của dbt](https://docs.getdbt.com/docs/mesh/govern/model-contracts) kiểm tên cột và kiểu dữ liệu lúc build. Nghĩ xem `74000` đổi thành `74` có làm đổi kiểu không.

## 5. Bảng mức trưởng thành: dòng Chất lượng dữ liệu

File: `capstone/van-hanh/muc-truong-thanh.md`. Chấm 1–5. **Mọi điểm từ 2 trở lên phải có đường dẫn tới một file trong repo** làm bằng chứng.

| Điểm | Mô tả | Bằng chứng tối thiểu |
|---|---|---|
| 1 · Tự phát | Lỗi được phát hiện khi người dùng phàn nàn | Không cần |
| 2 · Có ghi lại | Có quy tắc viết bằng lời cho CDE, có owner | `capstone/chat-luong/quy-tac-cde.md` |
| 3 · Đo được | Quy tắc chạy được, có ngưỡng số, có SLA và hành động | `dq_rules.sql`, `sla.csv` |
| 4 · Được quản lý | Có nhật ký sự cố có nguyên nhân gốc, lineage dùng để báo đúng người, hợp đồng với nguồn | `nhat-ky-su-co.md`, `lineage-cot.md`, `hop-dong-chat-luong.md` |
| 5 · Tối ưu | Quy tắc chạy tự động mỗi ngày, số liệu sự cố theo dõi theo tháng và giảm dần | Bằng chứng vận hành thật, không có trong lab này |

Sau Ngày 4, đa số nhóm thành thật ở mức 3. Ghi 4 khi cả ba file của mức 4 đã điền và khớp nhau.

## Nguồn

- DAMA International, *DAMA-DMBOK*, 2nd ed., chương Data Quality (các chiều chất lượng).
- [OpenLineage · Column lineage dataset facet](https://openlineage.io/docs/spec/facets/dataset-facets/column_lineage_facet/).
- [Bitol · Open Data Contract Standard, phần Data quality](https://bitol-io.github.io/open-data-contract-standard/latest/data-quality/).
- [dbt · Model contracts](https://docs.getdbt.com/docs/mesh/govern/model-contracts).
