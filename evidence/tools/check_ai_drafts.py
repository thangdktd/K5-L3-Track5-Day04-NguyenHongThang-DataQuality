"""Run unchanged official labkit against an external preview of AI drafts."""
from datetime import datetime, timezone
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys

ROOT=Path(__file__).resolve().parents[2]


def main():
    stamp=datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%S%fZ')
    preview=ROOT.parent/f'{ROOT.name}-ai-draft-review-{stamp}'
    preview.mkdir()
    tracked=subprocess.check_output(['git','ls-files'],cwd=ROOT,text=True).splitlines()
    for relative in tracked:
        source=ROOT/relative
        if source.is_file():
            target=preview/relative;target.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(source,target)
    for source in (ROOT/'evidence/ai-drafts').iterdir():
        if source.is_dir():shutil.copytree(source,preview/source.name,dirs_exist_ok=True)
    logs=ROOT/'evidence/draft-checks'/stamp;logs.mkdir(parents=True)
    env=dict(os.environ,PYTHONUTF8='1',PYTHONDONTWRITEBYTECODE='1')
    receipts=[]
    for name,flags in [('rules',['--chay-luat']),('labkit',[]),('day5',['--ngay-5'])]:
        args=[sys.executable,'-m','labkit',*flags,str(preview)]
        r=subprocess.run(args,cwd=ROOT,env=env,capture_output=True,text=True,encoding='utf-8',errors='replace')
        (logs/f'{name}.stdout.txt').write_text(r.stdout,encoding='utf-8')
        (logs/f'{name}.stderr.txt').write_text(r.stderr,encoding='utf-8')
        receipts.append({'name':name,'command':args,'exit_code':r.returncode})
        print(f'{name}: {r.returncode}')
    (logs/'receipts.json').write_text(json.dumps({'preview':str(preview),'commands':receipts},indent=2),encoding='utf-8')
    (ROOT/'evidence/latest-draft-check.txt').write_text(logs.relative_to(ROOT).as_posix(),encoding='utf-8')
    print(logs.relative_to(ROOT))


if __name__=='__main__':main()
