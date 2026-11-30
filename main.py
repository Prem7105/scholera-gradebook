"""Small command line interface for reproduction and isolated simulations."""
import argparse
from src.run import build
from src.scenarios import simulate

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    commands=parser.add_subparsers(dest='command')
    explain=commands.add_parser('explain'); explain.add_argument('--student-id',required=True)
    commands.add_parser('validate')
    scenario=commands.add_parser('simulate')
    scenario.add_argument('--late-penalty',type=float)
    scenario.add_argument('--no-drop-lowest-quiz',action='store_true')
    args=parser.parse_args()
    if args.command=='validate':
        from src.checks import main as verify
        verify()
    elif args.command=='simulate':
        overrides=[]
        if args.late_penalty is not None: overrides.append(f'late_penalty_per_started_day={args.late_penalty}')
        if args.no_drop_lowest_quiz: overrides.append('drop_lowest_quizzes=0')
        if not overrides: parser.error('Choose a simulation rule')
        result=simulate('cli_simulation',overrides)
        print('Rule: '+'; '.join(overrides))
        print(f"Students affected: {result['students_moved']}; largest absolute change: {result['max_absolute_change']:.2f} pp")
        for m in sorted(result['moves'],key=lambda m:(-abs(m['difference']),m['student_id'])):
            print(f"{m['student_id']}: {m['old']:.2f} -> {m['new']:.2f} ({m['difference']:+.2f} pp)")
    elif args.command=='explain':
        grades,trace=build(write_outputs=False)
        row=next((g for g in grades if g['student_id']==args.student_id),None)
        if row is None: parser.error('Student not in the reporting cohort')
        print(row)
        for item in trace:
            if item['student_id']==args.student_id: print(item)
    else:
        grades,trace=build()
        from src.reports import main as reports
        from src.register import main as register
        from src.hand_checks import main as hand
        register(reports())
        hand()
        print(f'Wrote {len(grades)} grades and {len(trace)} item rows.')

if __name__=='__main__': main()
