"""Ensure stale claims fail in their own context, not merely by numeric membership."""
import json
import pytest
from tools.audit_numbers import audit,ROOT

def test_current_pages_match(): audit()

def test_wrong_student_grade_rejected():
    facts=json.loads((ROOT/'trace/facts.json').read_text())
    facts['grades']['s1004']['grade']=facts['grades']['s1007']['grade']
    with pytest.raises(AssertionError,match='contextual claim'): audit(facts)

def test_wrong_section_mean_rejected():
    facts=json.loads((ROOT/'trace/facts.json').read_text())
    facts['sections']['47']['A']['mean']=facts['sections']['47']['B']['mean']
    with pytest.raises(AssertionError,match='contextual claim'): audit(facts)
