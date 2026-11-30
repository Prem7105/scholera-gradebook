"""Print student grade movements between two generated grade CSV files."""
import csv, json, sys
from pathlib import Path
def load(path):
    with open(path,newline='',encoding='utf-8') as f: return {r['student_id']:r for r in csv.DictReader(f)}
if __name__=='__main__':
    old,new=load(sys.argv[1]),load(sys.argv[2])
    scenario=Path(sys.argv[2]).with_suffix('.json')
    if scenario.exists():
        print('Rule change: ' + '; '.join(json.loads(scenario.read_text(encoding='utf-8')).get('rules',[])))
    for sid in sorted(set(old)|set(new)):
        a=float(old.get(sid,{'grade':0})['grade']); b=float(new.get(sid,{'grade':0})['grade'])
        if round(a,2)!=round(b,2): print(f"{sid}: {a:.2f} -> {b:.2f} ({b-a:+.2f}); rule/config change; flags={new.get(sid,{}).get('data_flags','')}")
