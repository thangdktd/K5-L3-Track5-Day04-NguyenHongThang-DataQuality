# Phiếu săn lỗi · 10 dòng · Chu trình 1 · Cá nhân · @thangdktd

> File: `du-lieu/chuyen_di_10_dong.csv`. Làm theo cặp trong 8 phút, rồi đổi phiếu với cặp bên cạnh để chấm chéo.
> Mỗi dòng ghi đúng một trong ba chữ: **Lỗi** (chắc chắn sai theo một quy tắc đã biết), **Nghi vấn** (bất thường, cần nghiệp vụ xác nhận), **Sạch**.
> Dòng Lỗi hoặc Nghi vấn ghi một trong sáu chiều: Chính xác, Đầy đủ, Nhất quán, Kịp thời, Duy nhất, Hợp lệ. Bằng chứng là cột và giá trị cụ thể, không viết "trông lạ".
> Cột "Phe thấy đau nhất" ghi Marketing, Tài chính hoặc Data Science: lỗi này làm hỏng quyết định của ai.

| Dòng | Chuyến | Lỗi hay nghi vấn | Chiều | Bằng chứng | Phe thấy đau nhất |
|---|---|---|---|---|---|
| 1 | CX1001 | Sạch | — | Giá 64.000 VND, kết thúc 08:31 sau đặt 08:02, ghi nhận 08:32. | — |
| 2 | CX1002 | Lỗi | Đầy đủ | `hoan_thanh` nhưng `gia_cuoc_vnd` trống. | Tài chính |
| 3 | CX1003 | Lỗi | Hợp lệ | `kenh=Doi tac` ngoài miền chuẩn. | Marketing |
| 4 | CX1004 | Lỗi | Nhất quán | `ket_thuc_luc=08:05` trước `dat_luc=08:20` cùng ngày. | Data Science |
| 5 | CX1005 | Lỗi | Kịp thời | Ghi nhận 25/11 lúc 10:15, sau kết thúc 22/11 lúc 09:01 hơn 73 giờ, vượt mốc đề xuất 2 giờ. | Marketing |
| 6 | CX1005 | Lỗi | Duy nhất | Lần xuất hiện thứ hai của `chuyen_id=CX1005`, trùng dòng 5. | Tài chính |
| 7 | CX1007 | Nghi vấn | Chính xác | `gia_cuoc_vnd=47` dưới mốc rà soát 5.000 VND. Cần chứng từ tính cước để xác nhận đơn vị. | Tài chính |
| 8 | CX1008 | Lỗi | Duy nhất | `tai_xe_id=TX0023-B` vi phạm quy ước mã chuẩn. Cần mapping để xác nhận danh tính tài xế. | Data Science |
| 9 | CX1009 | Lỗi | Hợp lệ | `ket_thuc_luc=2026-12-22 09:05` sau mốc ghi nhận của dòng 22/11 tới gần một tháng. | Data Science |
| 10 | CX1010 | Lỗi | Hợp lệ | `gia_cuoc_vnd=-45000` âm. | Tài chính |

**Cặp chấm chéo là:** Chưa có lượt chấm chéo của học viên. Codex đã đối chiếu phiếu với CSV gốc và log P1.

**Điểm cần thống nhất khi chấm:** Dòng 7 là một trong chín dòng cần phát hiện. Bằng chứng hiện có đủ gắn cờ nghi vấn, cần dữ liệu nghiệp vụ để xác nhận giá đúng.
