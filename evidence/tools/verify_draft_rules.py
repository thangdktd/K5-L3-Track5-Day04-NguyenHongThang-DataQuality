"""Exercise AI draft SQL on generated clean and deliberately corrupted fixtures.

These are public, self-created behavior checks, not the coach's hidden tests.
"""
from copy import deepcopy
import csv
from datetime import datetime, timedelta
import json
from pathlib import Path
import random
import sys

ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT))
from labkit import dulieu

OUT=ROOT/'evidence/sql-tests'
SQL=ROOT/'evidence/ai-drafts/capstone/chat-luong/dq_rules.sql'
TRIP_COLUMNS=next(csv.reader((ROOT/'du-lieu/chuyen_di_tuan48.csv').open(encoding='utf-8')))
PAY_COLUMNS=next(csv.reader((ROOT/'du-lieu/thanh_toan_tuan48.csv').open(encoding='utf-8')))
EXTRACT='2032-04-09 06:00'


def fixtures():
    base=dict.fromkeys(TRIP_COLUMNS,'')
    base.update(chuyen_id='SYN_A',hanh_khach_id='HK11111',tai_xe_id='TX1234',kenh='ung_dung',
                trang_thai='hoan_thanh',dat_luc='2032-04-08 10:00',ket_thuc_luc='2032-04-08 10:30',
                gia_cuoc_vnd='50000',ghi_nhan_luc='2032-04-08 10:31')
    free=dict(base,chuyen_id='SYN_FREE',gia_cuoc_vnd='0',ma_khuyen_mai='FREE100')
    cancelled=dict(base,chuyen_id='SYN_CANCEL',trang_thai='huy',tai_xe_id='',gia_cuoc_vnd='',ket_thuc_luc='')
    split=dict(base,chuyen_id='SYN_SPLIT')
    def payment(pid,cid,amount):
        return dict(thanh_toan_id=pid,chuyen_id=cid,so_tien=str(amount),don_vi='VND',
                    trang_thai='thanh_cong',thoi_diem='2032-04-08 10:32')
    return [base,free,cancelled,split],[payment('PAY_A','SYN_A',50000),payment('PAY_FREE','SYN_FREE',0),
                                           payment('PAY_SPLIT1','SYN_SPLIT',20000),payment('PAY_SPLIT2','SYN_SPLIT',30000)]


def run(name,trips,payments,extraction=EXTRACT):
    folder=OUT/name
    folder.mkdir(parents=True,exist_ok=True)
    paths=[]
    for filename,cols,rows in [('trips.csv',TRIP_COLUMNS,trips),('payments.csv',PAY_COLUMNS,payments)]:
        p=folder/filename
        with p.open('w',encoding='utf-8',newline='') as f:
            w=csv.DictWriter(f,fieldnames=cols);w.writeheader();w.writerows(rows)
        paths.append(p)
    results=dulieu.run_rules(SQL,*paths,extraction)
    errors={r.code:err for r,value,err in results if err}
    if errors: raise AssertionError(errors)
    return {r.code:value for r,value,err in results}


def main():
    OUT.mkdir(parents=True,exist_ok=True)
    trips,payments=fixtures()
    clean=run('clean',trips,payments)
    assert len(clean)==18 and all(v==0 for v in clean.values()),clean
    cases=[]
    for number in range(1,19):
        t,p=deepcopy(trips),deepcopy(payments)
        if number==1:t[0]['gia_cuoc_vnd']=''
        elif number==2:t[0]['gia_cuoc_vnd']='47';p[0]['so_tien']='47'
        elif number==3:t[0]['trang_thai']='not_a_status'
        elif number==4:t[0]['ket_thuc_luc']='2032-04-08 09:30'
        elif number==5:t[0]['tai_xe_id']=''
        elif number==6:t[0]['tai_xe_id']='ALIAS_PENDING'
        elif number==7:t[0]['kenh']='unknown_channel'
        elif number==8:t[0]['kenh']=''
        elif number==9:p[0]['don_vi']='nghin_VND'
        elif number==10:p[0]['so_tien']='70000'
        elif number==11:t.append(deepcopy(t[0]))
        elif number==12:t[0]['ghi_nhan_luc']='2032-04-11 10:31'
        elif number==13:t[0]['ket_thuc_luc']='2032-04-10 10:30'
        elif number==14:t[0]['ket_thuc_luc']=''
        elif number==15:p[0]['chuyen_id']='NO_SUCH_TRIP'
        elif number==16:p.append(deepcopy(p[0]))
        elif number==17:t[0]['gia_cuoc_vnd']='-100'
        elif number==18:p[0]['thoi_diem']='2032-04-10 10:30'
        values=run(f'mutant-{number:02}',t,p)
        code=f'DQ-R{number:02}'
        assert values[code]==1,(code,values)
        # Preserve behavior after renaming every key, shifting all dates and shuffling rows.
        for row in t:
            row['chuyen_id']='RENAMED_'+row['chuyen_id']
        for row in p:
            row['chuyen_id']='RENAMED_'+row['chuyen_id']; row['thanh_toan_id']='OTHER_'+row['thanh_toan_id']
        shift=timedelta(days=113)
        for row in t+p:
            for key,value in list(row.items()):
                if key in ('dat_luc','ket_thuc_luc','ghi_nhan_luc','thoi_diem') and value:
                    row[key]=(datetime.fromisoformat(value)+shift).strftime('%Y-%m-%d %H:%M')
        random.Random(number).shuffle(t);random.Random(number+100).shuffle(p)
        shifted=run(f'metamorphic-{number:02}',t,p,(datetime.fromisoformat(EXTRACT)+shift).strftime('%Y-%m-%d %H:%M'))
        assert shifted==values,(number,values,shifted)
        cases.append({'rule':code,'target_violation_count':values[code],'counts':values,'rename_shift_shuffle_equal':True})
    result={'provenance':'Generated synthetic cases, not hidden tests or coach answers',
            'clean_cases':'completed paid; FREE100 zero; cancelled missing driver/fare/end; split payment',
            'clean_counts':clean,'mutants':cases,'status':'PASS','limitations':['Does not establish approved thresholds','Does not validate undisclosed settlement/refund policies','Does not prove hidden-test performance']}
    (OUT/'results.json').write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding='utf-8')
    print('PASS: 18 rules zero on clean fixture; 18 targeted corruptions detected; 18 rename/date/order checks equal')


if __name__=='__main__':main()
