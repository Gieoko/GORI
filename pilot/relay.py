"""Offline review handoff for Relay Commons. Python 3.9+, standard library."""
import argparse
import hashlib
import json
import re
from pathlib import Path

ROLES = ("source", "reader")
PROMPTS = {
    "source": "Check scope and exceptions against the primary source. Cite a passage.",
    "reader": "Can a reader act on the advice? Give a correction or explain why it works.",
}


def handle(value):
    if not isinstance(value, str) or not re.fullmatch(r"[a-zA-Z0-9-]{1,39}", value):
        raise ValueError("Use a GitHub login without @")
    return value.lower()


def split(note):
    for key in ("issue", "author", "title", "body"):
        if not isinstance(note.get(key), str) or not note[key].strip():
            raise ValueError("Missing note field: " + key)
    handle(note["author"])
    data = json.dumps(note, sort_keys=True, separators=(",", ":")).encode()
    revision = hashlib.sha256(data).hexdigest()
    return {role: dict(note=note, role=role, revision=revision, prompt=PROMPTS[role],
                       reviewer="", decision="", reasoning="", minutes=None)
            for role in ROLES}


def collect(note, replies):
    tasks = split(note)
    people = {handle(note["author"])}
    reviews = {}
    for reply in replies:
        role = reply["role"]
        if role not in ROLES or role in reviews:
            raise ValueError("Unknown or duplicate role")
        if any(reply[key] != tasks[role][key] for key in ("note", "revision", "prompt")):
            raise ValueError("Stale or altered task. Review the current draft.")
        reviewer = handle(reply["reviewer"])
        if reviewer in people:
            raise ValueError("Need distinct author and reviewers")
        people.add(reviewer)
        if reply["decision"] not in ("support", "change", "uncertain"):
            raise ValueError("Expected support, change or uncertain")
        if not isinstance(reply["reasoning"], str) or not reply["reasoning"].strip():
            raise ValueError("Include reasoning")
        minutes = reply["minutes"]
        if minutes is not None and (type(minutes) is not int or minutes < 0):
            raise ValueError("Minutes must be a nonnegative integer or null")
        reviews[role] = {k: reply[k] for k in ("reviewer", "decision", "reasoning", "minutes")}
    missing = [role for role in ROLES if role not in reviews]
    status = "awaiting_reviews" if missing else "maintainer_check"
    if any(r["decision"] != "support" for r in reviews.values()):
        status = "needs_attention"
    return dict(issue=note["issue"], revision=tasks["source"]["revision"],
                status=status, missing=missing, reviews=reviews)


def read(path):
    obj = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(obj, dict):
        raise ValueError("Expected a JSON object")
    return obj


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=("split", "collect"))
    parser.add_argument("note", type=Path)
    parser.add_argument("paths", type=Path, nargs="*")
    args = parser.parse_args()
    try:
        note = read(args.note)
        if args.action == "split":
            if len(args.paths) != 1:
                parser.error("Supply one new output directory")
            packets = split(note)
            folder = args.paths[0]
            folder.mkdir()
            for role, task in packets.items():
                (folder / (role + ".json")).write_text(
                    json.dumps(task, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        else:
            print(json.dumps(collect(note, map(read, args.paths)), indent=2, ensure_ascii=False))
    except (KeyError, ValueError, OSError) as exc:
        parser.error(str(exc))
