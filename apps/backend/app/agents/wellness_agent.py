try:
    from langchain.chat_models import ChatOpenAI  # type: ignore
    _HAS_LLM = True
except Exception:
    ChatOpenAI = None  # type: ignore
    _HAS_LLM = False


class WellnessAgent:
    def __init__(self):
        if _HAS_LLM:
            self.llm = ChatOpenAI(temperature=0.7)
        else:
            self.llm = None

    async def process(self, user_input: str, user_id: str):
        """Process user input related to wellness recommendations.

        Returns an offline stub when an LLM is not available for safe local testing.
        """
        if not self.llm:
            return {
                "response": "(offline stub) Based on quick heuristics, try a short breathing exercise.",
                "wellness_score": 6.5,
                "recommendations": [
                    "Try a 2-minute mindfulness exercise",
                    "Set up 30-minute phone-free blocks"
                ],
            }

        # TODO: replace with LLM-backed wellness logic
        return {
            "response": "Based on your patterns...",
            "wellness_score": 7.5,
            "recommendations": [
                "Try a 2-minute mindfulness exercise",
                "Set up screen-free times",
            ],
        }