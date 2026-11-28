# Task Deadline Checker (SE Assignment #06)

Feature: given a task title, due date and priority, report OVERDUE / DUE_SOON / OK.
Fictional data only. Python 3.9+, standard library only.

## Run
    python tracker.py "Write report" 2026-12-01 high --today 2026-11-30
    python -m unittest -v          # 10 tests (T1-T10)

## Layers
- validation: `validate()`, `parse_date()`
- core logic: `classify()`, `check_task()`
- output: `format_result()`, `main()`

## Rules (identical in the low-code build)
- days_left = due_date - today (in days)
- days_left < 0 -> OVERDUE
- 0 <= days_left <= window -> DUE_SOON, window: low=1, medium=2, high=3
- otherwise OK
- title: 1-50 chars after trim, no control or invisible (zero-width, bidi) characters
- priority: low | medium | high (case-insensitive, trimmed)
- dates: strict YYYY-MM-DD, must be a real calendar date
- invalid input never raises; all errors are returned together
