from typing import List, Dict, Any

class ResultsAggregator:
    """Aggregate outputs from multiple agents into a single response."""

    def aggregate(self, agent_outputs: List[Dict[str, Any]]) -> Dict[str, Any]:
        combined_message_parts = []
        recommendations = []
        metadata = {"agents": []}

        for item in agent_outputs:
            task = item.get("task", {})
            result = item.get("result", {})
            metadata_entry = {"task_type": task.get("type"), "result_summary": result}
            metadata["agents"].append(metadata_entry)

            # collect textual responses
            text = result.get("response") if isinstance(result, dict) else str(result)
            if text:
                combined_message_parts.append(text)

            # collect recommendations lists
            recs = result.get("recommendations") or []
            if isinstance(recs, list):
                recommendations.extend(recs)

        final_message = " \n---\n ".join(combined_message_parts) if combined_message_parts else ""

        return {"response": final_message, "recommendations": recommendations, "metadata": metadata}
