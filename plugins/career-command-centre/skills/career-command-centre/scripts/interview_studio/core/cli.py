#!/usr/bin/env python3
"""Validate or report local Interview Studio records. No network or AI calls."""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

if __package__ in {None, ""}:
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from core.engine import (
    ContractError, append_event, import_passport, load_json, new_session,
    report, validate_plan, validate_session,
)


def emit(value, output=None):
    encoded = json.dumps(value, indent=2, ensure_ascii=False, allow_nan=False) + "\n"
    if output:
        # Exclusive create avoids silently replacing a retained audit record.
        with Path(output).open("x", encoding="utf-8") as stream:
            stream.write(encoded)
    else:
        print(encoded, end="")


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    validate = sub.add_parser("validate", help="Validate a plan and optional linked session/passport")
    validate.add_argument("--plan", required=True)
    validate.add_argument("--session")
    validate.add_argument("--passport", help="Also compare the plan candidate projection against this v4 source")
    summary = sub.add_parser("report", help="Compute the latest independent assessment report")
    summary.add_argument("--plan", required=True)
    summary.add_argument("--session", required=True)
    summary.add_argument("--output")
    imported = sub.add_parser("import-passport", help="Strict v4 import; original file is never modified")
    imported.add_argument("passport")
    imported.add_argument("--output")
    create = sub.add_parser("new-session", help="Create a linked empty session; history must be supplied by host API")
    create.add_argument("--plan", required=True)
    create.add_argument("--id", required=True)
    create.add_argument("--at", required=True)
    create.add_argument("--output")
    append = sub.add_parser("append-event", help="Validate and append an externally prepared event")
    append.add_argument("--plan", required=True)
    append.add_argument("--session", required=True)
    append.add_argument("--event", required=True)
    append.add_argument("--output", required=True, help="A NEW output filename; input session remains intact")
    args = parser.parse_args(argv)
    try:
        if args.command == "import-passport":
            emit(import_passport(load_json(args.passport)), args.output)
            return 0
        plan = load_json(args.plan)
        if args.command == "validate":
            errors = validate_session(plan, load_json(args.session)) if args.session else validate_plan(plan)
            if args.passport and import_passport(load_json(args.passport)) != plan.get("candidate"):
                errors.append("Candidate projection does not match the supplied Career Passport.")
            emit({"passed": not errors, "errors": errors})
            return 0 if not errors else 1
        if args.command == "new-session":
            emit(new_session(plan, args.id, args.at), args.output)
        elif args.command == "append-event":
            emit(append_event(plan, load_json(args.session), load_json(args.event)), args.output)
        elif args.command == "report":
            emit(report(plan, load_json(args.session)), args.output)
        return 0
    except (ContractError, OSError, ValueError, KeyError) as exc:
        emit({"passed": False, "error": str(exc)})
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
