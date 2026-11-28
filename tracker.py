"""Task Deadline Checker - SE Assignment #06 (code-based implementation).

One feature: given a task title, due date and priority, report whether the
task is OVERDUE, DUE_SOON or OK. Layers are kept separate:
  1. validation  - validate()
  2. core logic  - classify()
  3. output      - format_result() / main()
Fictional data only. No network, no files, no secrets.
"""
from __future__ import annotations

import argparse
import re
import sys
import unicodedata
from datetime import date

# "Due soon" window in days, per priority (inclusive).
SOON_WINDOW = {"low": 1, "medium": 2, "high": 3}
TITLE_MAX = 50
_DATE_RE = re.compile(r"^[0-9]{4}-[0-9]{2}-[0-9]{2}$")  # ASCII digits only


# ---------- 1. Validation ----------
def parse_date(value, field):
    """Return (date, None) or (None, error message). Strict YYYY-MM-DD."""
    if not isinstance(value, str) or not _DATE_RE.match(value.strip()):
        return None, f"{field}: must be in YYYY-MM-DD format"
    try:
        return date.fromisoformat(value.strip()), None
    except ValueError:
        return None, f"{field}: is not a real calendar date"


def validate(title, due_date, priority, today):
    """Return (cleaned_dict, errors_list). Never raises on bad input."""
    errors = []

    clean_title = title.strip() if isinstance(title, str) else ""
    if not clean_title:
        errors.append("title: must not be empty")
    elif len(clean_title) > TITLE_MAX:
        errors.append(f"title: must be at most {TITLE_MAX} characters")
    elif any(unicodedata.category(c) in ("Cc", "Cf") for c in clean_title):
        # Cc = control chars, Cf = invisible/format chars (zero-width, bidi override)
        errors.append("title: must not contain control or invisible characters")

    clean_priority = priority.strip().lower() if isinstance(priority, str) else ""
    if clean_priority not in SOON_WINDOW:
        errors.append("priority: must be one of low, medium, high")

    due, err = parse_date(due_date, "due_date")
    if err:
        errors.append(err)
    today_d, err = parse_date(today, "today")
    if err:
        errors.append(err)

    cleaned = {"title": clean_title, "priority": clean_priority,
               "due": due, "today": today_d}
    return cleaned, errors


# ---------- 2. Core logic ----------
def classify(due, today, priority):
    """Return (status, days_left). Pure function."""
    days_left = (due - today).days
    if days_left < 0:
        return "OVERDUE", days_left
    if days_left <= SOON_WINDOW[priority]:
        return "DUE_SOON", days_left
    return "OK", days_left


def check_task(title, due_date, priority, today=None):
    """Validate, then classify. Returns a result dict."""
    if today is None:
        today = date.today().isoformat()
    cleaned, errors = validate(title, due_date, priority, today)
    if errors:
        return {"ok": False, "status": None, "days_left": None, "errors": errors}
    status, days_left = classify(cleaned["due"], cleaned["today"], cleaned["priority"])
    return {"ok": True, "status": status, "days_left": days_left, "errors": [],
            "title": cleaned["title"], "priority": cleaned["priority"]}


# ---------- 3. Output ----------
def format_result(result):
    if not result["ok"]:
        return "INVALID INPUT:\n" + "\n".join(f"  - {e}" for e in result["errors"])
    n = result["days_left"]
    if result["status"] == "OVERDUE":
        detail = f"overdue by {abs(n)} day(s)"
    elif n == 0:
        detail = "due today"
    else:
        detail = f"{n} day(s) left"
    return f"[{result['status']}] {result['title']} ({result['priority']}): {detail}"


def main(argv=None):
    p = argparse.ArgumentParser(description="Task Deadline Checker")
    p.add_argument("title")
    p.add_argument("due_date", help="YYYY-MM-DD")
    p.add_argument("priority", help="low | medium | high")
    p.add_argument("--today", default=None, help="override today (YYYY-MM-DD)")
    args = p.parse_args(argv)
    result = check_task(args.title, args.due_date, args.priority, args.today)
    print(format_result(result))
    return 0 if result["ok"] else 1


if __name__ == "__main__":
    sys.exit(main())
