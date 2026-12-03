# Schema SQLite của bộ dữ liệu Day 04

Nguồn: header CSV và labkit/dulieu.py tại commit d2f996d78452e5b0a562befed6386c5ed957a0d9. Đây là schema để soạn SQL, không phải dữ liệu kiểm thử hoặc đáp án.

`chuyen_di(chuyen_id TEXT, hanh_khach_id TEXT, tai_xe_id TEXT, kenh TEXT, doi_tac_id TEXT, trang_thai TEXT, ma_khuyen_mai TEXT, dat_luc TEXT, ket_thuc_luc TEXT, gia_cuoc_vnd INTEGER, ghi_nhan_luc TEXT)`.

`thanh_toan(thanh_toan_id TEXT, chuyen_id TEXT, so_tien INTEGER, don_vi TEXT, trang_thai TEXT, thoi_diem TEXT)`.

Ô trống nạp thành NULL. Thời gian dạng YYYY-MM-DD HH:MM. Parameter :ngay_trich do runner truyền. Một SELECT/WITH SELECT trả một số đếm, không trả tỷ lệ thay số đếm; mô tả tỷ lệ/ngưỡng chấp nhận riêng trên thẻ.

Với dataset khác, kiểm header trước dùng schema này. Không bịa bảng biểu giá, danh mục khuyến mãi hoặc master tài xế khi chưa được cung cấp. Khuyến mãi và đơn vị tiền cần scope rõ. Chỉ viết SQL đọc, không chạy UPDATE/DELETE hoặc tạo bản sạch.
