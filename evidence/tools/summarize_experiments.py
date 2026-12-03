"""Extract actual tool outputs and inventories; do not infer a test PASS from exit 0."""
from collections import Counter, defaultdict
import json
from pathlib import Path
import re

ROOT=Path(__file__).resolve().parents[2]
TESTS=ROOT/'evidence/skill-tests'


def events(path):
    for line in path.read_text(encoding='utf-8').splitlines():
        try:yield json.loads(line)
        except json.JSONDecodeError:pass


def extract_profile(folder):
    calls=[]
    for event in events(folder/'events.jsonl'):
        item=event.get('item',{})
        if event.get('type')=='item.completed' and item.get('type')=='command_execution':
            command=item.get('command','')
            if 'profile.py' in command and 'py -X utf8' in command and item.get('exit_code')==0:
                output=item.get('aggregated_output','')
                if '# H' in output:
                    calls.append({'command':command,'output':output})
    if not calls:return None
    call=calls[0]
    (folder/'official-profile.stdout.txt').write_text(call['output'],encoding='utf-8')
    findings=[]
    for line in call['output'].splitlines():
        cols=[c.strip() for c in line.strip().strip('|').split('|')]
        if line.strip().startswith('|') and len(cols)==5 and cols[2] in ('LOI','NGHI_VAN','GHI_CHU'):
            findings.append(dict(row=cols[0],dimension=cols[1],level=cols[2],column=cols[3],description=cols[4],table='thanh_toan' if cols[0].startswith('TT:') else 'chuyen_di'))
    groups=defaultdict(list)
    for f in findings:
        if f['level']!='GHI_CHU':groups[(f['table'],f['dimension'],f['column'],f['level'])].append(f['row'])
    match=re.search(r'--tre-gio\s+(\d+(?:\.\d+)?)',call['command'])
    return {'command':call['command'],'lag_threshold_hours':float(match.group(1)) if match else 2.0,
            'findings':findings,'observed_groups':len(groups),
            'groups':[{'table':k[0],'dimension':k[1],'column':k[2],'level':k[3],'count':len(v),'rows':v} for k,v in sorted(groups.items())],
            'levels':dict(Counter(f['level'] for f in findings))}


def main():
    summaries=[]
    profiles={}
    for metadata in sorted(TESTS.glob('*/*/metadata.json')):
        folder=metadata.parent;m=json.loads(metadata.read_text(encoding='utf-8'))
        reads=[];tool_commands=[]
        for e in events(folder/'events.jsonl'):
            item=e.get('item',{})
            if e.get('type')=='item.completed' and item.get('type')=='command_execution':
                command=item.get('command','');tool_commands.append(command)
                # A command containing Get-Content + SKILL.md is evidence of an attempted read.
                # Read success/encoding is reviewed separately; no claim that this proves compliance.
                if 'Get-Content' in command and 'SKILL.md' in command:reads.append({'command':command,'exit_code':item.get('exit_code')})
        summary={'test':m['test_id'],'path':str(folder.relative_to(ROOT)),'sessions':m['session_ids'],
                 'exit_code':m['exit_code'],'skill_read_commands':reads,
                 'inventory_changes':m['inventory_changes'],'tool_commands':tool_commands}
        summaries.append(summary)
        profile=extract_profile(folder)
        if profile:
            profiles[folder.relative_to(ROOT).as_posix()]=profile
    valid_batch='evidence/skill-tests/20261203T211937286478+0700'
    left=profiles[valid_batch+'/script1'];right=profiles[valid_batch+'/script2']
    key=lambda f:(f['table'],f['row'],f['dimension'],f['level'],f['column'])
    raw_equal=(ROOT/valid_batch/'script1/official-profile.stdout.txt').read_bytes()==(ROOT/valid_batch/'script2/official-profile.stdout.txt').read_bytes()
    comparison={'script1':left,'script2':right,'same_finding_keys':sorted(map(key,left['findings']))==sorted(map(key,right['findings'])),
                'raw_output_equal':raw_equal,'same_actual_lag_parameter':left['lag_threshold_hours']==right['lag_threshold_hours'],
                'limitation':'Requested model/prompt/input/skill/script/permissions equal, but agent selected different lag parameters. This is observed parameter drift, not a controlled same-parameter repeatability PASS.',
                'baseline_coverage':'40 trip rows and 36 payment rows; 5 observed groups, 3 confirmed and 2 suspicious; not complete-week ground truth',
                'false_alarm_evaluation':'Known FREE100 exception not flagged by baseline or final assistant reports. Full false-positive rate unknown without coach truth.'}
    comparison['stage4']=profiles.get('evidence/skill-tests/20261203T212405733787+0700/stage4')
    (TESTS/'inventory-and-tool-summary.json').write_text(json.dumps(summaries,ensure_ascii=False,indent=2),encoding='utf-8')
    (TESTS/'comparison.json').write_text(json.dumps(comparison,ensure_ascii=False,indent=2),encoding='utf-8')
    print(json.dumps({'script1_groups':left['observed_groups'],'script1_levels':left['levels'],'script2_groups':right['observed_groups'],
                      'same_finding_keys':comparison['same_finding_keys'],'same_actual_lag_parameter':comparison['same_actual_lag_parameter'],
                      'raw_output_equal':raw_equal,'sessions':len(summaries)},indent=2))


if __name__=='__main__':main()
