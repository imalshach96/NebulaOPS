import json
from pathlib import Path
from typing import Dict, Any

DATA_DIR = Path(__file__).resolve().parents[2] / "data"
DATA_DIR.mkdir(parents=True, exist_ok=True)

class StateManager:
    """Simple file-backed state manager for per-user state.

    For MVP we persist a small JSON per user under apps/backend/data/.
    """

    def _path_for(self, user_id: str) -> Path:
        safe = str(user_id).replace("/", "_")
        return DATA_DIR / f"state_{safe}.json"

    def load(self, user_id: str) -> Dict[str, Any]:
        p = self._path_for(user_id)
        if not p.exists():
            return {}
        try:
            return json.loads(p.read_text(encoding="utf-8"))
        except Exception:
            return {}

    def save(self, user_id: str, state: Dict[str, Any]) -> None:
        p = self._path_for(user_id)
        p.write_text(json.dumps(state, ensure_ascii=False, indent=2), encoding="utf-8")
