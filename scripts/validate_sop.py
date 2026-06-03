#!/usr/bin/env python3
"""Validate that a generated workflow SOP has the core operational sections."""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path


REQUIRED_HEADINGS = [
    "Goal",
    "Trigger",
    "Required Inputs",
    "Expected Outputs",
    "Tools and Systems",
    "Current Workflow Decomposition",
    "Agent-Ready SOP",
    "Decision Points",
    "Failure Handling",
    "Acceptance Criteria",
    "Verification Checklist",
    "Reusable Codex/Claude Code Prompt",
]

RECOMMENDED_HEADINGS = [
    "Automation Opportunity Map",
    "Human Approval Gates",
    "Codex Execution Handoff",
    "Codex Automation Handoff",
]


def heading_present(text: str, heading: str) -> bool:
    pattern = rf"^#+\s+{re.escape(heading)}\s*$"
    return re.search(pattern, text, flags=re.MULTILINE) is not None


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate a workflow SOP markdown file.")
    parser.add_argument("path", type=Path, help="Path to the SOP markdown file")
    args = parser.parse_args()

    if not args.path.exists():
        print(f"ERROR: file not found: {args.path}", file=sys.stderr)
        return 2

    text = args.path.read_text(encoding="utf-8")
    missing = [heading for heading in REQUIRED_HEADINGS if not heading_present(text, heading)]
    recommended_missing = [
        heading for heading in RECOMMENDED_HEADINGS if not heading_present(text, heading)
    ]

    if missing:
        print("FAIL: missing required SOP sections:")
        for heading in missing:
            print(f"- {heading}")
        if recommended_missing:
            print("\nRecommended sections also missing:")
            for heading in recommended_missing:
                print(f"- {heading}")
        return 1

    print("PASS: required SOP sections are present.")
    if recommended_missing:
        print("Recommended sections missing:")
        for heading in recommended_missing:
            print(f"- {heading}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
