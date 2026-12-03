# Vai trò theo nguồn, bản nháp áp dụng Day 04

| CDE | Owner nghiệp vụ | Steward | Custodian |
|---|---|---|---|
| chuyen_di.gia_cuoc_vnd | Trưởng khối Vận hành | Steward dữ liệu chuyến đi | Trưởng Data Engineering |
| thanh_toan.so_tien, thanh_toan.don_vi | Trưởng khối Tài chính | Steward dữ liệu doanh thu | Trưởng Data Engineering |
| chuyen_di.trang_thai | Trưởng khối Vận hành | Steward dữ liệu chuyến đi | Trưởng Data Engineering |
| chuyen_di.tai_xe_id | Trưởng khối Vận hành | Steward dữ liệu chuyến đi | Trưởng Data Engineering |
| chuyen_di.kenh | Trưởng khối Vận hành | Steward dữ liệu chuyến đi | Trưởng Data Engineering |

Nguồn catalog Ngày 3 `capstone/catalog/README.md`, dòng 17–18, commit 86984f095cb6464756164179c5d21f82a90098c4; RACI Ngày 2 `ngay-02/lab-hoi-dong.md`, dòng 50–58, commit 4831d135cbfb0980fd3418d47fad0cba9b7fcfee. Các vai trò trên là mapping ở cấp bảng được ghi trong nguồn, chưa được học viên duyệt áp dụng riêng Day 04.

Với FK `chuyen_di.tai_xe_id`, bảng trên giữ Steward của bảng chuyến đi theo catalog. Miền master có Steward dữ liệu tài xế; cần nhóm xác nhận cơ chế phối hợp, không tuyên bố hai Steward là một. CDE ngoài năm nhóm trên không có mapping, phải hỏi nhóm.

Không lấy Owner trong ví dụ mẫu giá cước làm quyết định thay RACI/catalog. Không dùng vai trò Marketing downstream làm Owner toàn bộ nguồn.
