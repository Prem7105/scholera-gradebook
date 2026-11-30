"""Context-aware audit: regenerate keyed facts, then compare entire rendered pages."""
import json
from pathlib import Path
from src.reports import render

ROOT=Path(__file__).resolve().parents[1]

def audit(facts=None):
    facts=facts or json.loads((ROOT/'trace/facts.json').read_text(encoding='utf-8'))
    for name,expected in render(facts).items():
        actual=(ROOT/name).read_text(encoding='utf-8')
        assert actual==expected,f'Stale or edited contextual claim in {name}; regenerate from facts'
    assert len((ROOT/'REPORT.md').read_text().split())<=900,'Report exceeds word limit'
    student=(ROOT/'student_view.md').read_text()
    import re
    assert set(re.findall(r'\bs\d{4}\b',student))=={'s1018'},'Other student ID on student page'
    print('NUMBER AUDIT PASS: exact keyed rendering of five deliverables; report word cap; student-ID isolation.')

if __name__=='__main__': audit()
