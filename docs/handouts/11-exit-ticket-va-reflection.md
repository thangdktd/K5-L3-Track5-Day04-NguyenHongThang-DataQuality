# Handout 11 · Phiếu ra lớp và tự phản tư

## Phiếu ra lớp (cá nhân · trên giấy · 5 phút cuối buổi)

Viết tay, nộp tại lớp. Mỗi câu 0, 1 hoặc 2 điểm theo [rubric](../../RUBRIC.md#phiếu-ra-lớp-cá-nhân--trên-giấy--có-chấm).

```text
Họ tên: ........................   Nhóm: ..........   Ngày: ....../....../2026

1. Năm 2020, Public Health England bỏ sót gần 16.000 ca dương tính trong số liệu hằng ngày.
   Chiều chất lượng nào đã hỏng, và vì sao pipeline vẫn "chạy xanh"?

   ...........................................................................
   ...........................................................................

2. Lệch giữa lúc huấn luyện và lúc chạy (train-serve skew) là gì?
   Viết một quy tắc chất lượng bắt được nó cho mô hình chấm điểm tài xế của CaseCo
   (chiều, ngưỡng là con số, đo bằng gì).

   ...........................................................................
   ...........................................................................
```

## Ba hiểu lầm hay gặp

Đọc trước khi viết phiếu. Nếu câu trả lời của bạn dựa vào một trong ba ý dưới, viết lại.

| Hiểu lầm | Thực tế |
|---|---|
| "Lineage là sơ đồ vẽ một lần" | Pipeline đổi mỗi khi có người sửa SQL. Lineage cũ chỉ sai chỗ cần báo. Lineage có ích khi được cập nhật cùng code và dùng để quyết định báo ai. |
| "Có data contract thì không sợ nguồn đổi" | Hợp đồng là cam kết, không phải hàng rào. Nó cần quy tắc chạy được để phát hiện vi phạm, và có những thay đổi (đơn vị tiền) không làm đổi kiểu dữ liệu. |
| "Pipeline chạy xanh là dữ liệu đủ" | "Xanh" nghĩa là các bước không báo lỗi. Một bước lọc mất dòng, một file bị cắt bớt vẫn chạy xanh. Chiều Đầy đủ phải đo riêng. |

## Tự phản tư (không chấm · 10 phút sau buổi)

Ghi vào sổ riêng hoặc ghi chú cá nhân. Không đẩy lên repo nhóm.

1. Trong Lab 4, lần chạy nào khiến bạn bất ngờ nhất? Bạn đã đoán sai điều gì về cách trợ lý AI làm theo hướng dẫn?
2. Một quy tắc nhóm viết ra mà bạn chưa chắc là đúng. Bạn sẽ kiểm nó bằng cách nào?
3. Ở nơi làm việc (hoặc một ứng dụng bạn hay dùng), dữ liệu nào bạn tin mà chưa từng có ai đo chất lượng?
4. Phần nào trong buổi bạn muốn giảng viên giải thích lại ở Ngày 5?
