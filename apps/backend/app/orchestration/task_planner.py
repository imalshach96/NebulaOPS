from typing import Dict, Any, List

class TaskPlanner:
    """Create a list of tasks for agents based on the prompt.

    Tasks are simple dicts: {"type": "distraction"|"wellness", "payload": {...}}
    """

    def plan(self, prompt: Dict[str, Any]) -> List[Dict[str, Any]]:
        tasks = []
        intent = prompt.get("intent_hint", "unknown")

        if intent == "distraction":
            tasks.append({"type": "distraction", "payload": prompt})
            # still include a wellness quick-check
            tasks.append({"type": "wellness", "payload": {"message": "quick check", "user_id": prompt["user_id"]}})
        elif intent == "wellness":
            tasks.append({"type": "wellness", "payload": prompt})
        else:
            # When unknown: run a lightweight parallel set
            tasks.append({"type": "distraction", "payload": prompt})
            tasks.append({"type": "wellness", "payload": prompt})

        return tasks
