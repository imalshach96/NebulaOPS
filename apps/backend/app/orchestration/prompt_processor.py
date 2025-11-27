from typing import Dict, Any
import os
import json
import logging

try:
    from langchain.chat_models import ChatVertexAI
    from langchain.schema import HumanMessage, SystemMessage
    LANGCHAIN_AVAILABLE = True
except Exception:
    LANGCHAIN_AVAILABLE = False


class PromptProcessor:
    """Turn normalized input into internal prompt structures.

    Responsibilities:
    - Use Vertex AI (Gemini Pro) via LangChain to extract semantic meaning
      (intent, entities, sentiment, summary) from the user message.
    - Fall back to lightweight heuristics when Vertex/LangChain is unavailable
      or when parsing fails.
    """

    def __init__(self):
        self.logger = logging.getLogger(__name__)
        self.use_vertex = os.getenv("USE_VERTEX", "1") == "1" and LANGCHAIN_AVAILABLE

    def process(self, normalized_input: Dict[str, Any]) -> Dict[str, Any]:
        message = normalized_input["message"]
        user_id = normalized_input["user_id"]

        prompt = {
            "message": message,
            "user_id": user_id,
            "context": normalized_input.get("context", {}),
        }

        # Try Vertex AI via LangChain when available
        if self.use_vertex:
            try:
                semantic = self._call_vertex_semantic(message)
                if isinstance(semantic, dict):
                    # Merge recognized semantic fields into prompt
                    prompt.update(semantic)
            except Exception as e:
                self.logger.exception("Vertex semantic extraction failed, falling back to heuristics: %s", e)

        # Ensure intent_hint exists (fallback heuristics)
        if "intent_hint" not in prompt or not prompt.get("intent_hint"):
            lower = message.lower()
            intent = "unknown"
            if any(w in lower for w in ["distract", "focus", "notification", "app usage", "screen time"]):
                intent = "distraction"
            elif any(w in lower for w in ["stress", "wellbeing", "sleep", "mood", "calm"]):
                intent = "wellness"
            prompt["intent_hint"] = intent

        # Ensure other semantic fields exist with sensible defaults
        prompt.setdefault("entities", [])
        prompt.setdefault("sentiment", "neutral")
        prompt.setdefault("summary", "")

        return prompt

    def _call_vertex_semantic(self, message: str) -> Dict[str, Any]:
        """Call Vertex AI (Gemini Pro) via LangChain ChatVertexAI and parse JSON output.

        Expected JSON schema from the model:
        {
          "intent_hint": "distraction|wellness|unknown",
          "entities": ["entity1", ...],
          "sentiment": "positive|neutral|negative",
          "summary": "brief summary"
        }
        """
        project = os.getenv("VERTEX_PROJECT")
        location = os.getenv("VERTEX_LOCATION", "us-central1")
        model_name = os.getenv("VERTEX_MODEL", "gemini-pro")

        llm = ChatVertexAI(model_name=model_name, project=project, location=location, temperature=0.0)

        system = SystemMessage(content=(
            "You are an assistant that extracts structured semantic information from a user's chat message. "
            "Respond ONLY with a single valid JSON object using the exact schema:"
            " {\"intent_hint\": string, \"entities\": array, \"sentiment\": string, \"summary\": string}. "
            "Ensure values are concise. Sentiment should be one of: positive, neutral, negative."
        ))

        user = HumanMessage(content=f"Message: {message}")

        resp = llm([system, user])
        text = resp.content

        # Try to extract JSON substring and parse
        start = text.find("{")
        if start != -1:
            text = text[start:]

        try:
            data = json.loads(text)
        except Exception:
            # Parsing failed — attempt a very small heuristic parse or return defaults
            self.logger.debug("Failed to parse Vertex response as JSON: %s", text)
            return {"intent_hint": None, "entities": [], "sentiment": "neutral", "summary": ""}

        # Normalize sentiment
        sent = (data.get("sentiment") or "").lower()
        if sent.startswith("pos"):
            data["sentiment"] = "positive"
        elif sent.startswith("neg"):
            data["sentiment"] = "negative"
        else:
            data["sentiment"] = "neutral" if not sent else sent

        return data
