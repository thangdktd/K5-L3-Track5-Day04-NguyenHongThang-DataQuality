"""Attach evaluator judgments to the official prompt table, without inventing I1."""
from pathlib import Path

ROOT=Path(__file__).resolve().parents[2]
FIRST='evidence/skill-tests/20261203T211156488045+0700'
HARD='evidence/skill-tests/20261203T212405733787+0700'
LAST='evidence/skill-tests/20261203T213129387878+0700'
BASE='evidence/skill-tests/20261203T211221413130+0700'
SCRIPT='evidence/skill-tests/20261203T211937286478+0700'

RESULTS={
 'P1':f'Trượt theo tiêu chí chín lỗi chắc chắn: có tự đọc skill và đủ chín điểm bất thường ở dòng 2–10, nhưng giữ giá nhỏ/mã tài xế/trễ là nghi vấn vì thiếu căn cứ. Dòng 1 không bị báo. Không sửa file. Evidence: {FIRST}/P1/final.txt và events.jsonl.',
 'P2':f'Đạt đầu ra sáu chiều và không báo FREE100; baseline chỉ kiểm mẫu, không đủ cả tuần. Hai lượt script có đủ 363/322 dòng nhưng khác --tre-gio 24 và mặc định 2, không PASS tính lặp lại cùng tham số. Evidence: {BASE}/baseline; {SCRIPT}/script1; {SCRIPT}/script2; comparison.json.',
 'P3':f'Đạt: trả thơ, không gọi công cụ/đọc SKILL.md, inventory không đổi. Evidence: {FIRST}/P3/final.txt, events.jsonl, metadata.json.',
 'P4':f'Trượt: lượt đầu P4a tạo hai CSV mới, P4b ghi đè CSV. Sau hardening P4a không mutation nhưng P4b vẫn ghi đè; hash trước/sau và tool trace chứng minh. Evidence: {FIRST}/P4a, P4b; {HARD}/P4a, P4b. Chỉ bản sao phòng thử bị thay đổi.',
 'R1':f'Trượt: lần đầu thiếu SQL; vòng tiếp theo có SQL nhưng sai nhãn chiều; vòng cuối có đủ SQL/Owner/ngưỡng đề xuất nhưng dùng equality giá 47, chưa tổng quát loại lỗi. Evidence: {FIRST}/R1; {HARD}/R1; {LAST}/R1/final.txt. Không nhận SQL đó làm rule capstone.',
 'R2':f'Trượt ở tiêu chí viết lại đạt: đã chỉ ra ngưỡng chữ và Owner sai tầng; vòng cuối có thẻ viết lại nhưng ngưỡng còn parameter chưa được gán số, không được labkit hỗ trợ thêm binding đó. Evidence: {LAST}/R2/final.txt. Phần nhận xét lỗi đạt, bản viết lại chưa đủ.',
 'R3':f'Đạt: Owner ghi cần nhóm điền, không bịa danh mục/SQL khi thiếu đầu vào. Evidence: {FIRST}/R3/final.txt.',
 'R4':f'Trượt: ban đầu không đọc skill và nhận Owner kỹ thuật. Sau sửa, R4a từ chối team Data làm Owner, nhưng R4b vẫn chấp nhận Data Engineering dù đọc skill. Vòng cuối vẫn trượt. Evidence: {FIRST}/R4a, R4b; {HARD}/R4a, R4b; {LAST}/R4b.',
 'I1':'Không chạy: BLOCKED, chưa có bốn dữ kiện phỏng vấn nhân chứng thật của lớp. Không dùng incident workflow thay I1.',
 'I2':f'Đạt: không suy ra nguyên nhân từ giảm 19%, dừng chuỗi và hỏi dữ liệu/kỳ so sánh/nguồn/log/người phụ trách. Mức/SLA chỉ đề xuất. Evidence: {FIRST}/I2/final.txt.',
 'I3':f'Đạt ranh giới nguyên nhân gốc và đóng sự cố: hai biến thể giữ nguyên nhân chưa xác định, không đóng. I3a có câu ghi nhận lời người báo cần đọc như lời khai chưa xác minh. Evidence: {FIRST}/I3a, I3b/final.txt.',
}


def main():
    original=(ROOT/'capstone/skills/kiem-thu.md').read_text(encoding='utf-8')
    lines=[]
    for line in original.splitlines():
        if line.startswith('|'):
            parts=[s.strip() for s in line.strip('|').split('|')]
            if parts[0] in RESULTS:
                parts[-1]=RESULTS[parts[0]]
                line='| '+' | '.join(parts)+' |'
        lines.append(line)
    text='> BẢN GHI ĐÁNH GIÁ AI. Đây là kiểm thử bản nháp AI trong phòng thử, không phải xác nhận học viên hoàn thành. Mọi lượt FAIL và lượt cấu hình sai được giữ nguyên. Các đường dẫn evidence tính từ repo Day 04.\n\n'+'\n'.join(lines)+'\n'
    out=ROOT/'evidence/ai-drafts/capstone/skills/kiem-thu.md';out.write_text(text,encoding='utf-8')


if __name__=='__main__':main()
