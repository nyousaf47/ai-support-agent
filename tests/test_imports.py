import os
import subprocess
import sys
from pathlib import Path

MODULES = [
    "ai_support_agent",
    "ai_support_agent.config",
    "ai_support_agent.llm.client",
    "ai_support_agent.api.app",
]


def test_modules_import_without_env(tmp_path: Path) -> None:
    """A fresh interpreter, no LLM variables and no `.env`, imports everything."""
    prefixes = ("LLM_", "GROQ_", "OPENAI_")
    env = {k: v for k, v in os.environ.items() if not k.startswith(prefixes)}
    code = "; ".join(f"import {name}" for name in MODULES)

    result = subprocess.run(
        [sys.executable, "-c", code],
        cwd=tmp_path,
        env=env,
        capture_output=True,
        text=True,
    )

    assert result.returncode == 0, result.stderr
