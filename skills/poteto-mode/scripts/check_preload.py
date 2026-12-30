"""Check one full, preloaded SKILL.md in a single-turn Codex JSONL replay."""
import argparse
import json
import re
from pathlib import Path

# Read the simple name field only, never deserialize YAML from the transcript.
HEADER = r"^---[ \t]*\n(.*?)^---[ \t]*$"
HEADERS = re.compile(r"(?=" + HEADER + r")", re.M | re.S)
NAME = re.compile(r"""(?m)^name:[ \t]*['"]?([\w.-]+)['"]?[ \t]*(?:#.*)?$""")


def check(skill, log):
    expected = skill.read_text(encoding="utf-8-sig").strip()
    header = re.match(HEADER, expected, re.M | re.S)
    names = NAME.findall(header[1]) if header else []
    if len(names) != 1 or not expected[header.end():].strip():
        raise ValueError("Expected one named skill with a body")

    starts, ends = [], []
    copies = matches = 0
    with log.open(encoding="utf-8-sig") as stream:
        for line in stream:
            event = json.loads(line)
            item = event.get("payload", {})
            if event["type"] == "event_msg":
                if item.get("type") == "task_started":
                    starts.append(item["turn_id"])
                if item.get("type") == "task_complete":
                    ends.append(item["turn_id"])
            if event["type"] != "response_item" or item.get("type") != "message":
                continue
            if item.get("role") not in ("developer", "user"):
                continue
            for part in item["content"]:
                text = part.get("text", "").replace("\r\n", "\n")
                matches += text.count(expected)
                copies += sum(NAME.findall(h[1]).count(names[0]) for h in HEADERS.finditer(text))
    if len(starts) != 1 or not starts[0] or starts != ends:
        raise ValueError("Expected one completed turn")
    return {"same_name": copies, "expected_text": matches, "ok": copies == matches == 1}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("skill", type=Path)
    parser.add_argument("log", type=Path)
    args = parser.parse_args()
    try:
        result = check(args.skill, args.log)
    except (OSError, ValueError, TypeError, KeyError, AttributeError):
        parser.error("Invalid skill or replay. Check the header and completed turn.")
    print(json.dumps(result))
    return 0 if result["ok"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
