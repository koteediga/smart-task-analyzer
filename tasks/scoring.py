from datetime import date, datetime


def _parse_due_date(raw_due_date):
    """
    Accepts:
      - ISO date string (YYYY-MM-DD)
      - Python date object
      - None
    Returns: date object or None
    """
    if not raw_due_date:
        return None

    if isinstance(raw_due_date, date):
        return raw_due_date

    if isinstance(raw_due_date, str):
        try:
            return datetime.strptime(raw_due_date, "%Y-%m-%d").date()
        except ValueError:
            return None

    return None


def calculate_task_score(task_data):
    """
    Main Task Priority Algorithm.
    Higher score = Higher Priority.
    """

    today = date.today()
    score = 0

    # -----------------------------
    # 1. URGENCY (Due Date)
    # -----------------------------
    due_date = _parse_due_date(task_data.get("due_date"))

    if due_date:
        days_left = (due_date - today).days

        if days_left < 0:
            score += 100  # Overdue = VERY HIGH PRIORITY
        elif days_left <= 1:
            score += 70   # Due within 1 day
        elif days_left <= 3:
            score += 50   # Due within 3 days
        elif days_left <= 7:
            score += 30   # Due this week
        else:
            score += 10   # Has a due date, but far away
    else:
        score += 0  # No due date = neutral priority

    # -----------------------------
    # 2. IMPORTANCE (1–10)
    # -----------------------------
    importance = task_data.get("importance", 5)
    try:
        importance = int(importance)
    except:
        importance = 5

    importance = max(1, min(10, importance))  # clamp 1–10

    score += importance * 8  # give strong weight

    # -----------------------------
    # 3. EFFORT (Quick Wins)
    # -----------------------------
    estimated_hours = task_data.get("estimated_hours", 1)
    try:
        estimated_hours = int(estimated_hours)
    except:
        estimated_hours = 1

    if estimated_hours <= 2:
        score += 15  # quick wins
    elif estimated_hours >= 8:
        score -= 10  # very large tasks get slight penalty

    # -----------------------------
    # 4. DEPENDENCIES
    # -----------------------------
    deps = task_data.get("dependencies") or []

    if isinstance(deps, list) and len(deps) > 0:
        score -= 20  # tasks with dependencies are harder to start
    else:
        score += 10  # tasks with no dependencies get a boost

    return score
