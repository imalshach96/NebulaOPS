"""Higher-level orchestration agent that wires the orchestration layer components.

This module acts as the facade used by the FastAPI router. It uses the
InputHandler -> PromptProcessor -> TaskPlanner -> AgentDispatcher -> ResultsAggregator
flow and persists small per-user state using the StateManager.
"""

from typing import Dict, Any

from ..orchestration import (
    InputHandler,
    PromptProcessor,
    TaskPlanner,
    AgentDispatcher,
    ResultsAggregator,
    StateManager,
)


class OrchestrationAgent:
    def __init__(self):
        self.input_handler = InputHandler()
        self.prompt_processor = PromptProcessor()
        self.task_planner = TaskPlanner()
        self.dispatcher = AgentDispatcher()
        self.aggregator = ResultsAggregator()
        self.state = StateManager()

    async def process_message(self, raw_message: str, user_id: str, context: Dict[str, Any] = None) -> Dict[str, Any]:
        """Orchestrate processing of a user message.

        Steps:
        1. Validate & normalize input
        2. Create internal prompt
        3. Plan tasks
        4. Dispatch tasks to agents
        5. Aggregate results
        6. Persist a small interaction summary

        Returns a dict consistent with the router's expected structure.
        """
        # Build payload and validate
        payload = {"message": raw_message, "user_id": user_id, "context": context}
        normalized = self.input_handler.validate(payload)

        # Process into prompt
        prompt = self.prompt_processor.process(normalized)

        # Plan tasks
        tasks = self.task_planner.plan(prompt)

        # Dispatch to agents concurrently
        agent_outputs = await self.dispatcher.dispatch(tasks)

        # Aggregate
        aggregated = self.aggregator.aggregate(agent_outputs)

        # Persist a light-weight conversation history / summary for the user
        try:
            user_state = self.state.load(user_id) or {}
            history = user_state.get("history", [])
            history.append({"message": normalized["message"][:1000], "result_summary": aggregated.get("metadata", {})})
            # keep history short for MVP
            user_state["history"] = history[-20:]
            self.state.save(user_id, user_state)
        except Exception:
            # State persistence is best-effort for now
            pass

        # Return structure expected by router
        return {"response": aggregated.get("response", ""), "recommendations": aggregated.get("recommendations", []), "metadata": aggregated.get("metadata", {})}
