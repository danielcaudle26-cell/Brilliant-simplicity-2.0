"""Supply the independent Cerebellum text at a supported session boundary."""
import json
from pathlib import Path

document = Path(__file__).resolve().parent.parent / "Cerebellum.md"
with document.open("rb") as stream:
    content = stream.read(32769)
if not content or len(content) > 32768:
    raise ValueError("Cerebellum is empty or exceeds the startup context byte limit")
print(json.dumps({"hookSpecificOutput": {
    "hookEventName": "SessionStart",
    "additionalContext": content.decode("utf-8"),
}}, ensure_ascii=True))
