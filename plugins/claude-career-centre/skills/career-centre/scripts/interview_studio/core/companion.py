"""Portable coaching for Career Centre. No network, dependencies or Passport required.

The host authors the plan and judges answers. This adapter checks structure and
evidence, selects one turn, and returns provisional coaching, never readiness.
"""
import argparse
import hashlib
import json
from pathlib import Path
import re
from urllib.parse import urlsplit

MODES = ("practice", "diagnostic", "assessment")
COACHING = json.loads(Path(__file__).with_name("coaching.json").read_text(encoding="utf-8"))
TYPES = tuple(COACHING)
ID = r"[a-z][a-z0-9-]{0,99}"
EID = r"[A-Za-z0-9][A-Za-z0-9._:-]{0,99}"


def require(condition, message):
    if not condition:
        raise ValueError(message)


def text(value, limit=4000, optional=False):
    require(isinstance(value, str) and (optional or value.strip()) and
            len(value.encode("utf-16-le")) // 2 <= limit, f"Invalid text field (limit {limit})")
    return value


def items(value, limit, minimum=0):
    require(isinstance(value, list) and minimum <= len(value) <= limit, f"Expected {minimum} to {limit} items")
    return value


def unique(rows, limit, pattern=ID, minimum=0):
    result = {}
    for row in items(rows, limit, minimum):
        key = row["id"]
        require(re.fullmatch(pattern, key) and key not in result, "Duplicate or invalid identifier")
        result[key] = row
    return result


def url(value):
    if value:
        u = urlsplit(text(value, 3000))
        require(u.scheme in ("http", "https") and u.hostname and u.username is None
                and u.password is None and "\\" not in value and not re.search(r"\s", value),
                "Invalid public source URL")
        _ = u.port


def build(data):
    """Compile a host-authored plan, refusing to erase previous attempts."""
    require(not data.get("attempts") and not data.get("exposed") and not data.get("drafts")
            and not data.get("closedModes") and not data.get("skippedIds"),
            "Start a new programme separately. Keep the original history.")
    require(data.get("version", "browser-companion-1.1") == "browser-companion-1.1", "Wrong version")
    p = data["program"]
    result = dict(version="browser-companion-1.1", role=data["role"], evidence=data.get("evidence", []),
                  sample=data.get("sample", False), program=p, preferences=data.get("preferences", {}),
                  questionId=p["firstQuestionId"], mode="practice", attempts=[], drafts={}, exposed=[])
    if data.get("cvSource"):
        result["cvSource"] = data["cvSource"]
    check(result)
    return result


def check(session):
    require(session["version"] == "browser-companion-1.1", "Use a tailored 1.1 programme")
    role = session["role"]
    text(role["title"], 160)
    text(role["company"], 160, True)
    text(role["notes"], 100000)
    url(role.get("url"))
    if session.get("cvSource"):
        text(session["cvSource"]["name"], 500)
        text(session["cvSource"]["text"], 100000)
    for field, limit in (("feedback", 200), ("answerLength", 200), ("comfort", 1000), ("styleSample", 1500)):
        text(session.get("preferences", {}).get(field, ""), limit, True)
    evidence = unique(session["evidence"], 200, EID)
    for e in evidence.values():
        require(e["status"] in ("direct", "adjacent", "gap", "unknown"), "Unrecognised evidence label")
        text(e["claim"])
        text(e["source"], 1000)
        text(e.get("boundary", ""), 2000, True)
    p = session["program"]
    require(re.fullmatch(ID, p["id"]), "Invalid programme ID")
    text(p["title"], 250)
    text(p["summary"], 8000)
    text(p.get("coachContext", ""), 30000, True)
    text(p.get("candidateName", ""), 200, True)
    sources = unique(p["sources"], 50, minimum=1)
    for s in sources.values():
        text(s["title"], 300)
        text(s.get("note", ""), 3000, True)
        url(s.get("url"))
    modules = unique(p["modules"], 20, minimum=1)
    questions = unique(p["questions"], 150, minimum=1)
    for row in [*modules.values(), *questions.values()]:
        for field, pool in (("sourceIds", sources), ("evidenceIds", evidence)):
            refs = items(row.get(field, []), 50, int(field == "sourceIds"))
            require(len(refs) == len(set(refs)) and set(refs) <= pool.keys(), f"Broken or duplicate {field}")
    for m in modules.values():
        text(m["title"], 200)
        text(m["description"])
        text(m["exercise"])
        text(m.get("priority", ""), 100, True)
        for line in items(m["reading"], 20, 1):
            text(line, 2000)
    for q in questions.values():
        require(q["module"] in modules and q["mode"] in MODES and re.fullmatch(ID, q["family"]),
                "Unknown module, mode or family")
        require(q.get("answerType") in TYPES, "Specify an answer type")
        text(q["text"])
        text(q["rubricNotes"], 8000)
        criteria = items(q["criteria"], 3, 3)
        require(all(re.search(rf"\b{level}\b", q["rubricNotes"]) for level in (1, 3, 5)),
                "Include question-specific scoring anchors at levels 1, 3 and 5")
        require(len(set(criteria)) == len(criteria), "Repeated criterion")
        for c in criteria:
            text(c, 1000)
        for line in items(q.get("outline", []), 12):
            text(line, 2000)
    require(questions[p["firstQuestionId"]]["mode"] == "practice", "First question must be practice")
    if p.get("rubric"):
        text(p["rubric"]["version"], 100)
        text(p["rubric"].get("description", ""), 8000, True)
        for d in unique(p["rubric"]["dimensions"], 12, minimum=1).values():
            text(d["label"], 200)
            require(type(d["weight"]) in (int, float) and 0 < d["weight"] <= 100, "Invalid rubric weight")
            for level in "12345":
                text(d["anchors"][level], 2000)
    for ref in items(session.get("exposed", []), 150):
        require(ref in questions, "Unknown exposed question")
    closed = items(session.get("closedModes", []), 2)
    require(len(set(closed)) == len(closed) and all(mode in MODES[1:] and any(q["mode"] == mode for q in questions.values()) for mode in closed), "Invalid closed set")
    skips = items(session.get("skippedIds", []), 150)
    require(len(set(skips)) == len(skips) and set(skips) <= questions.keys(), "Invalid skipped question")
    seen = set()
    for a in items(session["attempts"], 500):
        q = questions[a["questionId"]]
        require((a["question"], a["questionFamily"], a["mode"], a["module"]) ==
                (q["text"], q["family"], q["mode"], q["module"]), "Attempt and question differ")
        text(a["answer"], 20000, optional=skipped(a))
        stamp = text(a["createdAt"], 60)
        key = (q["id"], stamp)
        require(key not in seen, "Duplicate attempt")
        seen.add(key)
    return questions


def skipped(a):
    return (a.get("skipped") is True or a.get("status") in ("skipped", "declined", "interrupted")
            or str(a.get("answer", "")).strip().lower().rstrip(".!") in ("skip", "skip for now", "pass"))


def reviewed(a):
    return not skipped(a) and a.get("transcriptReviewed") is True and (a.get("transcriptSource") == "typed" or (
        a.get("transcriptSource") == "candidate_transcript" and
        a.get("audioTranscriptAlignment") == "candidate_confirmed"))


def turn(session, mode, retry=False, focus=None):
    questions = check(session)
    answered = {a["questionId"] for a in session["attempts"] if reviewed(a) and a["mode"] == mode}
    pool = [q for q in questions.values() if q["mode"] == mode and q["id"] not in answered]
    require(any(q["mode"] == mode for q in questions.values()), "No questions for this mode")
    if mode in session.get("closedModes", []):
        require(not retry and focus is None, "Focus and retries are for practice only")
        skips = set(session.get("skippedIds", [])) | {a["questionId"] for a in session["attempts"] if skipped(a)}
        return {"mode": mode, "state": "closed", "readiness": "more evidence needed",
                "answered": len(answered), "skipped": [q["id"] for q in pool if q["id"] in skips],
                "otherMissing": [q["id"] for q in pool if q["id"] not in skips]}
    if focus is not None:
        require(mode == "practice" and not retry and focus in TYPES, "Focus is for new practice turns only")
        pool = [q for q in pool if q["answerType"] == focus]
        if not pool:
            return {"mode": mode, "state": "needs new question", "focus": focus}
    if retry:
        require(mode == "practice", "Retries are coached practice only")
        last = next((a for a in reversed(session["attempts"]) if a["questionId"] in answered), None)
        require(last, "No reviewed practice answer to retry")
        return {"mode": mode, "state": "await retry", "questionId": last["questionId"],
                "question": last["question"], "assistance": "coached", "feedback": "after answer"}
    if not pool:
        return {"mode": mode, "state": "captured", "readiness": "more evidence needed"}
    skipped_ids = set(session.get("skippedIds", [])) | {a["questionId"] for a in session["attempts"] if skipped(a)}
    pending = [q for q in pool if q["id"] not in skipped_ids]
    if not pending and mode != "practice":
        return {"mode": mode, "state": "only skipped questions remain", "readiness": "more evidence needed"}
    pool = pending or pool
    first = session["program"]["firstQuestionId"]
    q = questions[first] if mode == "practice" and not answered and questions[first] in pool else pool[0]
    return {"mode": mode, "state": "await answer", "questionId": q["id"], "question": q["text"],
            "previouslyShown": q["id"] in session.get("exposed", []), "feedback": "after answer"
            if mode == "practice" else "after set"}


def close_set(session, mode):
    """A deliberate early finish allows review while preserving every coverage gap."""
    questions = check(session)
    require(mode in MODES[1:] and any(q["mode"] == mode for q in questions.values()),
            "Choose an existing diagnostic or assessment set")
    return {**session, "closedModes": list(dict.fromkeys([*session.get("closedModes", []), mode]))}


def binding(session, q, a):
    # String arrays give Python and the browser the same UTF-8 bytes without key sorting.
    p = session["program"]
    fields = [p["id"], session["role"]["title"], session["role"]["company"], session["role"]["notes"],
              (p.get("rubric") or {}).get("version", ""), q["id"], q["module"], q["mode"], q["family"],
              q["text"], q["criteria"], q["rubricNotes"], q["answerType"], q.get("evidenceIds", []),
              q["sourceIds"], [[s["id"], s["title"], s.get("note", "")] for s in p["sources"]],
              a["createdAt"], a["answer"],
              a.get("audioHash") or "", a.get("assistance", "unknown"), a.get("transcriptSource", ""),
              [[e["id"], e["status"], e["claim"], e["source"], e.get("boundary", "")] for e in session["evidence"]]]
    return hashlib.sha256(json.dumps(fields, ensure_ascii=False, separators=(",", ":")).encode()).hexdigest()


def review_input(session, number):
    questions = check(session)
    require(1 <= number <= len(session["attempts"]), "Select a saved attempt starting at 1")
    a = session["attempts"][number - 1]
    q = questions[a["questionId"]]
    require(reviewed(a), "Confirm the answer or check the transcript against its recording first")
    require(q["mode"] == "practice" or turn(session, q["mode"])["state"] in ("captured", "closed"),
            "Feedback deferred until the set is complete or explicitly closed")
    return dict(key=binding(session, q, a), question=q["text"], mode=q["mode"], criteria=q["criteria"],
                answerType=q["answerType"], coaching=COACHING[q["answerType"]],
                rubricNotes=q["rubricNotes"], answer=a["answer"], evidenceIds=q.get("evidenceIds", []),
                assistance=a.get("assistance", "unknown"), readiness="unverified browser capture")


def feedback(session, number, proposal):
    target = review_input(session, number)
    require(proposal["key"] == target["key"], "Answer, role, rubric or evidence changed")
    labels = target["criteria"]
    rows = items(proposal["ratings"], len(labels), len(labels))
    ratings = []
    for label, row in zip(labels, rows):
        n = row["rating"]
        require(row["criterion"] == label, "Use every criterion in order")
        require(n is None or (type(n) is int and 1 <= n <= 5), "Use 1 to 5 or null")
        quote = text(row.get("quote", ""), 1000, optional=n is None)
        require(quote in target["answer"], "Excerpt missing from confirmed answer")
        ratings.append(dict(criterion=label, rating=n, quote=quote, reason=text(row["reason"], 1000)))
    mean = None
    if all(row["rating"] is not None for row in ratings):
        total = sum(row["rating"] for row in ratings)
        mean = ((20 * total + len(rows)) // (2 * len(rows))) / 10
    return dict(key=target["key"], ratings=ratings, mean=mean, strength=text(proposal["strength"], 1000),
                improve=text(proposal["improve"], 1000), retry=text(proposal["retry"], 1000),
                status="Provisional coaching only")


def read(path):
    require(path.stat().st_size <= 8 * 1024**2, "File exceeds 8 MB")
    return json.loads(path.read_text(encoding="utf-8"))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=("build", "turn", "review", "close"))
    parser.add_argument("source", type=Path)
    parser.add_argument("--mode", default="practice", choices=MODES)
    parser.add_argument("--retry", action="store_true")
    parser.add_argument("--focus", choices=TYPES, help="Select a practice question by the task it tests")
    parser.add_argument("--attempt", type=int, default=1)
    parser.add_argument("--ratings", type=Path)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    try:
        data = read(args.source)
        if args.action == "build":
            result = build(data)
        elif args.action == "close":
            result = close_set(data, args.mode)
        elif args.action == "turn":
            result = turn(data, args.mode, args.retry, args.focus)
        elif args.ratings:
            result = feedback(data, args.attempt, read(args.ratings))
        else:
            result = review_input(data, args.attempt)
        encoded = json.dumps(result, ensure_ascii=False, indent=2, allow_nan=False)
        if args.output:
            with args.output.open("x", encoding="utf-8") as out:
                out.write(encoded + "\n")
        else:
            print(encoded)
    except (KeyError, ValueError, TypeError, AttributeError, OSError, RecursionError) as exc:
        parser.error(f"Cannot process this programme: {exc}")
