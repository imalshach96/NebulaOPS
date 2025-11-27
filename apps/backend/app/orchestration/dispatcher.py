import asyncio
from typing import List, Dict, Any
from ..agents.distraction_agent import DistractionAgent
from ..agents.wellness_agent import WellnessAgent

class AgentDispatcher:
    """Dispatch tasks to sub-agents and gather results.

    Uses asyncio.gather to run tasks concurrently where possible.
    """

    def __init__(self):
        self.distraction_agent = DistractionAgent()
        self.wellness_agent = WellnessAgent()

    async def dispatch(self, tasks: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        coros = []
        for t in tasks:
            ttype = t.get("type")
            payload = t.get("payload", {})
            if ttype == "distraction":
                coros.append(self.distraction_agent.process(payload.get("message", ""), payload.get("user_id", "")))
            elif ttype == "wellness":
                coros.append(self.wellness_agent.process(payload.get("message", ""), payload.get("user_id", "")))
            else:
                # unknown task -> no-op
                async def _noop():
                    return {"response": "no-op", "type": ttype}
                coros.append(_noop())

        # Run concurrently and return results in same order
        results = await asyncio.gather(*coros, return_exceptions=False)
        # attach task type for downstream
        enriched = []
        for t, r in zip(tasks, results):
            out = {"task": t, "result": r}
            enriched.append(out)
        return enriched
