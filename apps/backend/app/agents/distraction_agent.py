try:
    from langchain.chat_models import ChatOpenAI  # type: ignore
    _HAS_LLM = True
except Exception:
    ChatOpenAI = None  # type: ignore
    _HAS_LLM = False


class DistractionAgent:
    def __init__(self):
        if _HAS_LLM:
            # lazy instantiate an LLM to avoid hard dependency at import-time
            self.llm = ChatOpenAI(temperature=0.7)
        else:
            self.llm = None

    async def process(self, user_input: str, user_id: str):
        """Process user input related to distraction analysis.

        The implementation is resilient: if LangChain/OpenAI is not available
        it returns an offline stub suitable for local development.
        """
        # If no LLM available, return a deterministic offline response
        if not self.llm:
            return {
                "response": "(offline stub) I've analyzed your app usage and found frequent short sessions.",
                "distraction_level": "medium",
                "recommendations": [
                    "Try batching notifications",
                    "Set a 25-minute focus timer"
                ],
            }

        # TODO: call LLM-based analysis when available
        # Placeholder: use LLM to analyze (implementation left for later)
        return {
            "response": "I've analyzed your app usage...",
            "distraction_level": "high",
            "recommendations": [
                "Consider enabling focus mode",
                "Take a 5-minute break",
            ],
        }