# Common test suite (today = 2026-11-30). Same 10 cases for code and low-code.

| ID | Category | Title | Due date | Priority | Expected |
|----|----------|-------|----------|----------|----------|
| T1 | Normal | Write report | 2026-12-10 | medium | OK, 10 days left |
| T2 | Normal | Pay lab fee | 2026-11-29 | low | OVERDUE, -1 |
| T3 | Boundary | Submit A6 | 2026-11-30 | low | DUE_SOON, 0 (due today) |
| T4 | Boundary | Prepare demo | 2026-12-03 | high | DUE_SOON, 3 |
| T5 | Boundary | Prepare demo | 2026-12-04 | high | OK, 4 |
| T6 | Invalid | Task | 30-11-2026 | high | error: due_date: must be in YYYY-MM-DD format |
| T7 | Invalid | Task | 2026-02-30 | high | error: due_date: is not a real calendar date |
| T8 | Invalid | (3 spaces) | 2026-12-10 | low | error: title: must not be empty |
| T9 | Invalid | Task | 2026-12-10 | urgent | error: priority: must be one of low, medium, high |
| T10 | Repeated | Task | 2026-12-01 | medium | DUE_SOON, 1 - run twice, identical result |

Columns still to fill by hand: Code observed | Low-code observed | Pass/Fail.
