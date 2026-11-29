.PHONY: grades verify
grades:
	python -m src.run
verify: grades
	python -m src.checks
