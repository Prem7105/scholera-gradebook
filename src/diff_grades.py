"""Print student grade movements between two generated grade CSV files."""
import csv, sys
def load(path):
    with open(path,newline='',encoding='utf-8') as f: return {r['student_id']:r for r in csv.DictReader(f)}
if __name__=='__main__':
    old,new=load(sys.argv[1]),load(sys.argv[2])
    for sid in sorted(set(old)|set(new)):
        a=float(old.get(sid,{'grade':0})['grade']); b=float(new.get(sid,{'grade':0})['grade'])
        if round(a,2)!=round(b,2): print(f"{sid}: {a:.2f} -> {b:.2f} ({b-a:+.2f}); rule/config change; flags={new.get(sid,{}).get('data_flags','')}")
