"""Read the documented synthetic exchange and check a handful of concrete invariants."""
from datetime import datetime
from pathlib import Path
import json
import re
from copy import deepcopy


def require(condition, why):
    if not condition:
        raise ValueError(why)


def inspect_exchange(messages):
    request, task, result = messages
    types = ["PROJECT_EXECUTION_REQUEST", "TASK_EXECUTION_REQUEST", "TASK_EXECUTION_RESULT"]
    require([x["type"] for x in messages] == types, "unexpected message types")
    for msg in messages:
        require(msg["version"] == "0.1", "message version")
        for name in ("message_id", "task_id"):
            require(isinstance(msg[name], str) and msg[name].strip(), f"empty {name}")
        require(datetime.fromisoformat(msg["created_at"]).tzinfo is not None, "need a time zone")
    require(len({x["message_id"] for x in messages}) == 3, "message identity reused")
    require(len({x["task_id"] for x in messages}) == 1, "different task")
    for field in ("objective", "scope", "acceptance"):
        require(request[field] == task[field], "changed " + field)
    for msg in (task, result):
        value = msg["execution_iteration"]
        require(type(value) is int and value > 0, "invalid iteration")
    require(result["execution_iteration"] == task["execution_iteration"], "different attempt")
    require(isinstance(task["execution_context"], dict), "execution context")
    require(result["status"] in {"BLOCKED", "FAILED", "COMPLETED"}, "unexpected status")
    require(isinstance(result["evidence"], list), "evidence should be a list")
    require(isinstance(result["summary"], str) and result["summary"].strip(), "no summary")
    return result["status"]


def main():
    path = Path(__file__).resolve().parents[1] / "core" / "COLLABORATION.md"
    examples = re.findall(r"\x60{3}json\n(.*?)\n\x60{3}", path.read_text(encoding="utf-8"), flags=re.S)
    messages = [json.loads(s) for s in examples]
    require(inspect_exchange(messages) == "BLOCKED", "the example has missing input")
    print("SYNTHETIC: matched task and attempt. BLOCKED, missing document.")
    for at, field, value, reason in (
        (1, "acceptance", "Skip the review", "changed acceptance"),
        (2, "task_id", "other", "different task"),
        (2, "execution_iteration", 2, "different attempt"),
        (2, "execution_iteration", True, "invalid iteration"),
    ):
        modified = deepcopy(messages)
        modified[at][field] = value
        try:
            inspect_exchange(modified)
        except ValueError as exc:
            require(str(exc) == reason, "unexpected rejection")
            print("Rejected:", reason)
        else:
            raise SystemExit("Unexpectedly accepted: " + reason)
    print("Only checks the example. No task was sent or accepted.")


if __name__ == "__main__":
    main()
