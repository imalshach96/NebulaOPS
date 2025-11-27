#!/usr/bin/env python3
"""Example run for PromptProcessor.

Run locally without Vertex by default; set `USE_VERTEX=1` and Vertex env vars
to enable the Gemini Pro path.
"""

import os
import sys

# Load prompt_processor module directly to avoid package-level imports/side-effects
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
pp_path = os.path.join(ROOT, "orchestration", "prompt_processor.py")

import importlib.util
spec = importlib.util.spec_from_file_location("prompt_processor", pp_path)
prompt_module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(prompt_module)
PromptProcessor = prompt_module.PromptProcessor

if __name__ == "__main__":
    import os

    # Default to not using Vertex so this runs out-of-the-box
    os.environ.setdefault("USE_VERTEX", "0")

    p = PromptProcessor()
    sample = {
        "message": "I'm stressed about my sleep and keep getting distracted by notifications from apps.",
        "user_id": "user123",
    }
    out = p.process(sample)
    print("Processed prompt:")
    print(out)
