"""Small raw-table fixtures. Expected results are syllabus arithmetic, not snapshots."""
from datetime import datetime, timedelta
import hashlib
import duckdb
import pytest
from src.run import build, load_rules, ROOT
from src.scenarios import simulate

DUE=datetime(2026,11,1)

@pytest.fixture
def fixture_db(tmp_path):
    path=tmp_path/'fixture.duckdb'
    with duckdb.connect(str(path)) as db:
        db.execute('CREATE TABLE enrollments(student_id VARCHAR,status VARCHAR)')
        db.execute("INSERT INTO enrollments VALUES ('s1','active')")
        db.execute('CREATE TABLE assessments(assessment_id VARCHAR,title VARCHAR,category VARCHAR,due_at TIMESTAMP,points_possible DOUBLE)')
        db.execute('CREATE TABLE questions(question_id VARCHAR,assessment_id VARCHAR,points DOUBLE)')
        db.execute('CREATE TABLE responses(response_id VARCHAR,student_id VARCHAR,question_id VARCHAR,submitted_at TIMESTAMP,score DOUBLE,graded_at TIMESTAMP,answer VARCHAR)')
        db.execute('CREATE TABLE regrades(student_id VARCHAR,question_id VARCHAR,new_score DOUBLE,regraded_at TIMESTAMP,regrade_id VARCHAR)')
        db.execute('CREATE TABLE assignment_submissions(submission_id VARCHAR,student_id VARCHAR,assessment_id VARCHAR,submitted_at TIMESTAMP,score DOUBLE,graded_at TIMESTAMP)')
    return path

def insert(path,sql,values=None):
    with duckdb.connect(str(path)) as db: db.execute(sql,values or [])

def assignment(path,score=80,seconds=0,aid='h',due=DUE):
    insert(path,'INSERT INTO assessments VALUES (?,?,?,?,?)',[aid,aid,'assignment',due,100])
    if score!='missing': insert(path,'INSERT INTO assignment_submissions VALUES (?,?,?,?,?,?)',[aid,'s1',aid,due+timedelta(seconds=seconds),score,due+timedelta(days=8)])

def quiz(path,aid,score=8,possible=10):
    insert(path,'INSERT INTO assessments VALUES (?,?,?,?,?)',[aid,aid,'quiz',DUE,possible])
    insert(path,'INSERT INTO questions VALUES (?,?,?)',[aid+'q',aid,possible])
    if score!='missing': insert(path,'INSERT INTO responses VALUES (?,?,?,?,?,?,?)',[aid+'r','s1',aid+'q',DUE,score,DUE,'A'])

def calculate(path,overrides=()): return build(load_rules(overrides),write_outputs=False,database=path)

@pytest.mark.parametrize('seconds,expected',[(0,80),(1,70),(60,70),(3600,70),(86400,70),(86401,60),(259200,50),(432000,30),(864000,30)])
def test_started_days(fixture_db,seconds,expected):
    # 80 raw minus 10 per started day; at most 50 deducted from possible 100.
    assignment(fixture_db,seconds=seconds)
    assert calculate(fixture_db)[0][0]['grade']==expected

def test_floor_zero(fixture_db):
    assignment(fixture_db,score=3,seconds=1) # max(0,3-10)=0.
    assert calculate(fixture_db)[0][0]['grade']==0

def test_missing(fixture_db):
    assignment(fixture_db,score='missing') # Past due missing: 0/100.
    assert calculate(fixture_db)[0][0]['grade']==0

def test_pending_and_rescale(fixture_db):
    assignment(fixture_db,score=None);quiz(fixture_db,'q') # Only 8/10 quiz counts; weight becomes 1.
    grades,trace=calculate(fixture_db)
    assert grades[0]['grade']==80 and grades[0]['provisional']=='true'
    assert next(t for t in trace if t['assessment_id']=='h')['status']=='ungraded'

def test_empty_undefined(fixture_db):
    assignment(fixture_db,score=None) # No observed category denominator: undefined, not zero.
    assert calculate(fixture_db)[0][0]['grade'] is None

def test_future_submitted_excluded(fixture_db):
    assignment(fixture_db,due=datetime(2026,12,1))
    grades,trace=calculate(fixture_db)
    assert grades[0]['grade'] is None and trace[0]['status']=='not_yet_due_excluded'

def test_single_quiz_no_drop(fixture_db):
    quiz(fixture_db,'a',6) # One counting quiz: 6/10 remains.
    assert calculate(fixture_db)[0][0]['grade']==60

def test_two_quizzes_drop(fixture_db):
    quiz(fixture_db,'a',6);quiz(fixture_db,'b',8) # Drop 6/10; 8/10 remains.
    assert calculate(fixture_db)[0][0]['grade']==80

def test_tied_drop(fixture_db):
    quiz(fixture_db,'a',6);quiz(fixture_db,'b',6)
    g,t=calculate(fixture_db)
    assert g[0]['grade']==60 and [r['assessment_id'] for r in t if r['dropped']]==['a']

def test_unequal_possible(fixture_db):
    quiz(fixture_db,'a',8,10);quiz(fixture_db,'b',10,20) # Drop 50%, keep 80%, not lowest raw score.
    assert calculate(fixture_db)[0][0]['grade']==80

def test_missing_drop_A(fixture_db):
    quiz(fixture_db,'a','missing');quiz(fixture_db,'b',8)
    assert calculate(fixture_db)[0][0]['grade']==80

def test_missing_drop_B(fixture_db):
    quiz(fixture_db,'a','missing');quiz(fixture_db,'b',8) # Submitted quiz drops; missing remains zero.
    assert calculate(fixture_db,['drop_reading=B'])[0][0]['grade']==0

def test_zero_minimum(fixture_db):
    quiz(fixture_db,'a','missing');quiz(fixture_db,'b',8) # Only one nonzero: no drop, 8/20=40%.
    assert calculate(fixture_db,['zero_counts_for_minimum=false'])[0][0]['grade']==40

def test_missing_question_excluded(fixture_db):
    quiz(fixture_db,'a',8)
    insert(fixture_db,"INSERT INTO questions VALUES ('missing','a',2)")
    assert calculate(fixture_db)[0][0]['grade'] is None

def test_regrade_latest_lower(fixture_db):
    quiz(fixture_db,'a',8)
    insert(fixture_db,"INSERT INTO regrades VALUES ('s1','aq',9,'2026-11-02','rg1'),('s1','aq',5,'2026-11-03','rg2')")
    assert calculate(fixture_db)[0][0]['grade']==50 # Latest 5/10, even when lower.

def test_duplicate_with_regrade(fixture_db):
    quiz(fixture_db,'a',8)
    insert(fixture_db,"INSERT INTO responses VALUES ('copy','s1','aq','2026-11-01',9,'2026-11-02','A')")
    insert(fixture_db,"INSERT INTO regrades VALUES ('s1','aq',9,'2026-11-02','rg1')")
    assert calculate(fixture_db)[0][0]['grade']==90 # Once, not (8+9)/10.

@pytest.mark.parametrize('score',[8,9])
def test_unexplained_duplicate_rejected(fixture_db,score):
    quiz(fixture_db,'a',8)
    insert(fixture_db,"INSERT INTO responses VALUES ('copy','s1','aq','2026-11-01',?,'2026-11-02','A')",[score])
    with pytest.raises(ValueError,match='Unresolved duplicate'): calculate(fixture_db)

def test_dropped_excluded(fixture_db):
    assignment(fixture_db)
    insert(fixture_db,"INSERT INTO enrollments VALUES ('withdrawn','dropped')")
    assert [g['student_id'] for g in calculate(fixture_db)[0]]==['s1']

def test_nonstudent_excluded(fixture_db):
    assignment(fixture_db)
    insert(fixture_db,"INSERT INTO enrollments VALUES ('s9001','active')")
    assert [g['student_id'] for g in calculate(fixture_db)[0]]==['s1']

def test_determinism(fixture_db):
    assignment(fixture_db)
    assert calculate(fixture_db)==calculate(fixture_db)

def test_simulation_isolation():
    paths=[ROOT/'grades.csv',ROOT/'trace/grade_trace.csv']
    before=[hashlib.sha256(p.read_bytes()).hexdigest() for p in paths]
    simulate('test_isolation',['late_penalty_per_started_day=0.05'])
    assert before==[hashlib.sha256(p.read_bytes()).hexdigest() for p in paths]

@pytest.mark.parametrize('override,message',[
    ('category_weights.quiz=0.2','sum to 1'),
    ('late_rounding=calendar','late_rounding'),
    ('cohort_scope=48','cohort_scope'),
    ('unknown_rule=1','Unknown rule'),
    ('drop_lowest_quizzes=-1','nonnegative integer'),
])
def test_invalid_rule_configuration_rejected(override,message):
    # Invalid policy settings must fail before source records are interpreted.
    with pytest.raises(ValueError,match=message): load_rules([override])
