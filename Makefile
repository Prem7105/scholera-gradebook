.PHONY: grades verify
grades:
	python main.py
verify: grades
	python main.py validate
