# Python Programming Practical - Tasks 2-10

**Name:** Victoria Mwende Charles
**Admission Number:** T006/304006/2024

## Description of Files

| File | Description |
|------|--------------|
| `task2_syntax_pep8.py` | Zen of Python principles, PEP 8 style, comments/docstring, snake_case variables |
| `task3_data_types.py` | Python data types: int, float, bool, string, list, tuple, set, dictionary, type casting |
| `task4_control_structures.py` | if-elif-else grade classifier, for/while loops, break/continue, nested loop multiplication table |
| `task5_functions.py` | Built-in functions, user-defined functions, default parameters, *args, lambda + map(), variable scope |
| `task6_oop.py` | Animal class, class variables, instance counter, Dog subclass (inheritance), encapsulated age attribute |
| `task7_numpy_pandas_matplotlib.py` | NumPy arrays and arithmetic, Pandas DataFrame and filtering, Matplotlib bar chart and line graph |
| `task8_net_salary_calculator.py` | Captures employee details and computes gross pay, PAYE, NHIF, NSSF, and net pay |
| `task9_disease_diagnosis.py` | Captures patient details and two symptoms, matches to a diagnosis using conditionals |
| `task10_ml_knn_naive_bayes.py` | KNN and Naive Bayes classification on the Iris dataset, with accuracy evaluation |

## Requirements
Install dependencies with:
```
pip install -r requirements.txt
```

## How to Run
Each file can be run independently:
```
python filename.py
```
Some files (`task4`, `task8`, `task9`) prompt for input via the keyboard when run.

## Notes
- Task 7's line graph is saved as `student_marks_trend.png` when the
  script runs.
- Task 10 uses the Iris dataset (built into scikit-learn via
  `load_iris()`), as recommended for beginners since it requires no
  external download or data cleaning.
- Task 8's PAYE bracket thresholds (Ksh 30,000 / 50,000 / 80,000) are
  based on the exercise as implemented - confirm against lecture notes
  if your instructor specified different figures.