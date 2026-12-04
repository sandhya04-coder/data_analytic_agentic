from langgraph.types import Send
from schemas.planning_schema import PlanningTaskType
from schemas.state import AnalyticsState


def route_after_intent(state: AnalyticsState) -> str:
    """
    Route ambiguous analytical queries to human clarification (once).
    If clarification was already attempted and the request is still non-analytical
    or unclarified, route directly to `blocked_plan_node`.
    """
    intent = state["intent"]
    if intent.needs_clarification:
        if not state.get("clarification_response"):
            return "clarify_intent"
        return "blocked_plan_node"
    return "planning_node"


def route_after_planning(state: AnalyticsState):
    """
    If the plan is blocked (e.g., out-of-range dates), skip SQL execution
    and jump straight to analysis/reporting with the documented limitations.
    Otherwise fan out executable tasks in parallel via LangGraph `Send`.
    """
    plan = state["plan"]
    executable_tasks = [
        t for t in plan.tasks if t.task_type != PlanningTaskType.DATA_DISCOVERY
    ]

    if not plan.is_executable or not executable_tasks:
        return "blocked_plan_node"

    return [
        Send(
            "sql_task_worker",
            {
                "active_task": task,
                "plan": plan,
                "intent": state["intent"],
                "user_email": state.get("user_email", ""),
            },
        )
        for task in plan.tasks
    ]