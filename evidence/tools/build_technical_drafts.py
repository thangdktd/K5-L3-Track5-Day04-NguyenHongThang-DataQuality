"""Generate consistent AI draft rule cards, SQL and SLA from one rule register."""
from pathlib import Path
import csv
import json

ROOT=Path(__file__).resolve().parents[2]
OUT=ROOT/'evidence/ai-drafts'
OPS='Trưởng khối Vận hành'
FIN='Trưởng khối Tài chính'

# id, dimension, cde, name, predicate-count SQL, scope, threshold, action, severity
RULES=[
('01','Đầy đủ','chuyen_di.gia_cuoc_vnd','Giá cước có mặt ở chuyến hoàn thành',"SELECT COUNT(*) FROM chuyen_di WHERE trang_thai='hoan_thanh' AND gia_cuoc_vnd IS NULL;",'Chuyến hoàn thành mỗi lần trích','≤ 0,5% chuyến hoàn thành','cach_ly',2),
('02','Chính xác','chuyen_di.gia_cuoc_vnd','Sàng lọc nghi vấn sai thang tiền',"SELECT COUNT(*) FROM chuyen_di WHERE trang_thai='hoan_thanh' AND gia_cuoc_vnd>0 AND gia_cuoc_vnd<5000 AND COALESCE(TRIM(ma_khuyen_mai),'')='';",'Chuyến hoàn thành không khuyến mãi, giá dương; chỉ sàng lọc nghi vấn','0 dòng nghi vấn dưới 5000 VND chưa được đối soát','canh_bao',3),
('03','Hợp lệ','chuyen_di.trang_thai','Miền trạng thái chuyến đi',"SELECT COUNT(*) FROM chuyen_di WHERE trang_thai IS NULL OR trang_thai NOT IN ('hoan_thanh','huy');",'Tất cả chuyến mỗi lần trích','0 dòng ngoài miền','cach_ly',2),
('04','Nhất quán','chuyen_di.trang_thai','Thứ tự thời gian của chuyến hoàn thành',"SELECT COUNT(*) FROM chuyen_di WHERE trang_thai='hoan_thanh' AND julianday(ket_thuc_luc)<julianday(dat_luc);",'Chuyến hoàn thành có hai thời điểm phân tích được','0 dòng kết thúc trước đặt','cach_ly',2),
('05','Đầy đủ','chuyen_di.tai_xe_id','Tài xế có mặt khi hoàn thành',"SELECT COUNT(*) FROM chuyen_di WHERE trang_thai='hoan_thanh' AND (tai_xe_id IS NULL OR TRIM(tai_xe_id)='');",'Chuyến hoàn thành, không áp cho hủy trước nhận','0 dòng thiếu tài xế','cach_ly',2),
('06','Hợp lệ','chuyen_di.tai_xe_id','Mã tài xế cần đối chiếu master',"SELECT COUNT(*) FROM chuyen_di WHERE tai_xe_id IS NOT NULL AND NOT (tai_xe_id GLOB 'TX[0-9][0-9][0-9][0-9]');",'Mã không NULL, chỉ kiểm định dạng đề xuất, không kết luận trùng người','0 mã ngoài mẫu chưa được master xác nhận','canh_bao',3),
('07','Hợp lệ','chuyen_di.kenh','Miền kênh bán',"SELECT COUNT(*) FROM chuyen_di WHERE kenh IS NOT NULL AND kenh NOT IN ('ung_dung','doi_tac','doanh_nghiep');",'Kênh có giá trị trên mọi chuyến','0 giá trị ngoài miền','cach_ly',2),
('08','Đầy đủ','chuyen_di.kenh','Kênh có mặt',"SELECT COUNT(*) FROM chuyen_di WHERE kenh IS NULL OR TRIM(kenh)='';",'Tất cả chuyến','0 dòng thiếu kênh','cach_ly',2),
('09','Nhất quán','thanh_toan.don_vi','Đơn vị của nguồn cho phép cộng trực tiếp',"SELECT COUNT(*) FROM thanh_toan WHERE trang_thai='thanh_cong' AND (don_vi IS NULL OR don_vi<>'VND');",'Thanh toán thành công đưa vào tổng doanh thu VND','0 dòng sai hoặc thiếu đơn vị VND','chan',1),
('10','Chính xác','thanh_toan.so_tien','Đối soát thanh toán và giá cước',"SELECT COUNT(*) FROM chuyen_di AS c WHERE c.trang_thai='hoan_thanh' AND c.gia_cuoc_vnd>=0 AND COALESCE(TRIM(c.ma_khuyen_mai),'')='' AND (SELECT COUNT(*) FROM chuyen_di AS d WHERE d.chuyen_id=c.chuyen_id)=1 AND EXISTS (SELECT 1 FROM thanh_toan AS t WHERE t.chuyen_id=c.chuyen_id AND t.trang_thai='thanh_cong') AND NOT EXISTS (SELECT 1 FROM thanh_toan AS t WHERE t.chuyen_id=c.chuyen_id AND t.trang_thai='thanh_cong' AND (t.don_vi IS NULL OR t.don_vi<>'VND' OR t.so_tien IS NULL)) AND (SELECT SUM(t.so_tien) FROM thanh_toan AS t WHERE t.chuyen_id=c.chuyen_id AND t.trang_thai='thanh_cong')<>c.gia_cuoc_vnd;",'Chuyến hoàn thành duy nhất, giá không âm, không khuyến mãi, có thanh toán VND đầy đủ; cần xác nhận đã đối soát xong và không hoàn tiền','0 chuyến lệch VND sau đối soát','canh_bao',2),
('11','Duy nhất','chuyen_di.chuyen_id','Khóa chuyến duy nhất',"SELECT COALESCE(SUM(n-1),0) FROM (SELECT COUNT(*) AS n FROM chuyen_di WHERE chuyen_id IS NOT NULL GROUP BY chuyen_id HAVING COUNT(*)>1);",'Tất cả khóa không NULL; số dòng dư n-1','0 dòng dư','cach_ly',2),
('12','Kịp thời','chuyen_di.ghi_nhan_luc','Độ trễ ghi nhận',"SELECT COUNT(*) FROM chuyen_di WHERE trang_thai='hoan_thanh' AND (julianday(ghi_nhan_luc)-julianday(ket_thuc_luc))*24>24;",'Chuyến hoàn thành có hai mốc phân tích được; chưa bao gồm thiếu mốc','0 dòng ghi nhận trễ hơn 24 giờ','canh_bao',3),
('13','Kịp thời','chuyen_di.ket_thuc_luc','Thời điểm kết thúc không sau mốc trích',"SELECT COUNT(*) FROM chuyen_di WHERE julianday(ket_thuc_luc)>julianday(:ngay_trich);",'Mọi dòng có thời điểm kết thúc phân tích được','0 dòng kết thúc sau mốc trích','cach_ly',2),
('14','Đầy đủ','chuyen_di.ket_thuc_luc','Thời điểm kết thúc bắt buộc khi hoàn thành',"SELECT COUNT(*) FROM chuyen_di WHERE trang_thai='hoan_thanh' AND (ket_thuc_luc IS NULL OR TRIM(ket_thuc_luc)='');",'Chuyến hoàn thành','0 dòng thiếu thời điểm kết thúc','cach_ly',2),
('15','Nhất quán','thanh_toan.chuyen_id','Thanh toán tham chiếu chuyến tồn tại',"SELECT COUNT(*) FROM thanh_toan AS t WHERE t.chuyen_id IS NULL OR NOT EXISTS (SELECT 1 FROM chuyen_di AS c WHERE c.chuyen_id=t.chuyen_id);",'Tất cả thanh toán; NOT EXISTS tránh nhân dòng do khóa nguồn trùng','0 dòng mồ côi','cach_ly',2),
('16','Duy nhất','thanh_toan.thanh_toan_id','Khóa thanh toán duy nhất',"SELECT COALESCE(SUM(n-1),0) FROM (SELECT COUNT(*) AS n FROM thanh_toan WHERE thanh_toan_id IS NOT NULL GROUP BY thanh_toan_id HAVING COUNT(*)>1);",'Tất cả khóa thanh toán không NULL; số dòng dư','0 dòng dư','cach_ly',2),
('17','Hợp lệ','chuyen_di.gia_cuoc_vnd','Giá cước không âm',"SELECT COUNT(*) FROM chuyen_di WHERE gia_cuoc_vnd<0;",'Giá cước không NULL; giá 0 được giữ để xét khuyến mãi','0 dòng âm','cach_ly',2),
('18','Kịp thời','thanh_toan.thoi_diem','Thanh toán không phát sinh sau trích',"SELECT COUNT(*) FROM thanh_toan WHERE julianday(thoi_diem)>julianday(:ngay_trich);",'Thời điểm thanh toán phân tích được','0 dòng sau mốc trích','canh_bao',3),
]


def owner(cde):
    return FIN if cde.startswith('thanh_toan.') else OPS


def main():
    folder=OUT/'capstone/chat-luong'
    folder.mkdir(parents=True,exist_ok=True)
    cards=['# Quy tắc chất lượng CaseCo, bản nháp AI\n\nNguồn: Codex. Học viên chưa chỉnh sửa hoặc duyệt. Tất cả ngưỡng, severity, hành động và SLA dưới đây là ĐỀ XUẤT, chưa áp dụng vận hành.\n\nOwner của năm CDE chính chép từ nguồn trong owners.md. Với khóa/thời điểm khác, Owner chỉ kế thừa cấp bảng từ catalog, cần nhóm bổ sung mapping trước dùng skill sinh rule cho các cột đó.\n\nSQL trả số đếm theo điều kiện dòng. Với ngưỡng phần trăm, so số đếm với mẫu số chuyến hoàn thành cùng lần trích. Các rule có thể chồng lặp, không cộng thành tổng dòng lỗi duy nhất.\n\nDQ-R02/R06 chỉ sàng lọc nghi vấn. DQ-R10 cần xác nhận mô hình đối soát/hoàn tiền; chưa dùng để chặn tự động.\n']
    sql=['-- Bản nháp AI do Codex soạn, chưa được học viên duyệt.\n-- Quy tắc tổng quát, không hardcode ID hoặc ngày. :ngay_trich do runner cung cấp.\n']
    rows=[]
    registry=[]
    action_labels={'chan':'chặn','canh_bao':'cảnh báo','cach_ly':'cách ly'}
    for rid,dim,cde,name,query,scope,threshold,action,severity in RULES:
        code='DQ-R'+rid
        title=owner(cde)
        cards.append(f'### {code} · {name}\n\n| Trường | Giá trị |\n|---|---|\n| Chiều | {dim} |\n| CDE và phạm vi | `{cde}` · {scope} |\n| Ngưỡng | {threshold}; ĐỀ XUẤT, chưa duyệt |\n| Đo bằng | `capstone/chat-luong/dq_rules.sql` {code}; kiểm trước bước pipeline dùng cột, mỗi lần trích |\n| Owner | {title} |\n| Khi trượt | Mở sự cố mức {severity}, báo {title}, Steward miền và bên dùng; đề xuất, chưa phê duyệt |\n| Phục vụ quyết định | Doanh thu theo kênh và/hoặc đặc trưng, thưởng tài xế theo downstream của cột |\n\n**Nguồn:** Codex nháp từ schema Day 04, catalog/hợp đồng Day 03; học viên chưa duyệt. **Hành động khi trượt:** {action_labels[action]}\n')
        if rid in ('08','14','15','16'):
            cards.append('Giải thích kết quả 0: tuần đang kiểm có thể không có loại vi phạm này. Kiểm tra tự tạo trong evidence/sql-tests chứng minh rule phát hiện được trường hợp hỏng tương ứng; không sửa rule chỉ để số vi phạm khác 0.\n')
        sql.append(f'-- {code} | {dim} | {cde}\n-- {scope}. Ngưỡng đề xuất: {threshold}.\n{query}\n')
        rows.append([code,cde,dim,threshold,action,severity,title,{1:4,2:24,3:72}[severity],f'{title}; Steward miền; người dùng dashboard hoặc nhóm Khoa học dữ liệu theo downstream'])
        registry.append(dict(id=code,dimension=dim,cde=cde,name=name,sql=query,scope=scope,threshold=threshold,action=action,severity=severity,owner=title,approval='AI proposal, not approved'))
    (folder/'quy-tac-cde.md').write_text('\n'.join(cards),encoding='utf-8')
    (folder/'dq_rules.sql').write_text('\n'.join(sql),encoding='utf-8')
    with (folder/'sla.csv').open('w',encoding='utf-8',newline='') as f:
        writer=csv.writer(f)
        writer.writerow(['ma_quy_tac','cde','chieu','nguong','hanh_dong','muc_do','owner','sla_khoanh_vung_gio','bao_cho'])
        writer.writerows(rows)
    (folder/'rule-register.json').write_text(json.dumps(registry,ensure_ascii=False,indent=2),encoding='utf-8')
    print(f'Generated {len(RULES)} AI draft rules, cards and SLA rows')


if __name__=='__main__': main()
