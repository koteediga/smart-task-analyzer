import json
from django.http import JsonResponse, HttpResponseBadRequest
from django.views.decorators.http import require_POST
from django.views.decorators.csrf import csrf_exempt

from .scoring import calculate_task_score


def build_explanation(task, score):
    """
    Creates a human-readable explanation for why a task got its score.
    """
    parts = []

    due = task.get("due_date", "N/A")
    importance = task.get("importance", "N/A")
    hours = task.get("estimated_hours", "N/A")
    deps = len(task.get("dependencies", []))

    parts.append(f"Due Date: {due}.")
    parts.append(f"Importance: {importance}.")
    parts.append(f"Estimated Hours: {hours}.")
    parts.append(f"Dependencies: {deps}.")
    parts.append(f"Final score: {score}.")

    return " ".join(parts)


# ---------------------------------------------
# 1. ANALYZE API
# ---------------------------------------------
@csrf_exempt
@require_POST
def analyze_tasks(request):
    """
    POST /api/tasks/analyze/
    Returns all tasks sorted by score.
    """
    try:
        payload = json.loads(request.body.decode("utf-8"))
    except json.JSONDecodeError:
        return HttpResponseBadRequest("Invalid JSON.")

    tasks = payload.get("tasks")
    if not isinstance(tasks, list):
        return HttpResponseBadRequest("`tasks` must be a list.")

    results = []

    for task in tasks:
        if not isinstance(task, dict):
            continue

        score = calculate_task_score(task)
        results.append({**task, "score": score})

    # Sort by score descending
    results.sort(key=lambda t: t["score"], reverse=True)

    return JsonResponse({"tasks": results}, status=200)


# ---------------------------------------------
# 2. SUGGEST API
# ---------------------------------------------
@csrf_exempt
@require_POST
def suggest_tasks(request):
    """
    POST /api/tasks/suggest/
    Returns top 3 tasks with explanations.
    """
    try:
        payload = json.loads(request.body.decode("utf-8"))
    except json.JSONDecodeError:
        return HttpResponseBadRequest("Invalid JSON.")

    tasks = payload.get("tasks")
    if not isinstance(tasks, list):
        return HttpResponseBadRequest("`tasks` must be a list.")

    results = []

    for task in tasks:
        score = calculate_task_score(task)
        explanation = build_explanation(task, score)
        results.append({**task, "score": score, "explanation": explanation})

    # Sort and take top 3
    results.sort(key=lambda t: t["score"], reverse=True)
    top_three = results[:3]

    return JsonResponse(
        {
            "top_tasks": top_three,
            "message": "Here are your top 3 recommended tasks for today."
        },
        status=200
    )
