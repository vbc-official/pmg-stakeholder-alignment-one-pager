#!/usr/bin/env python3
"""Python runner and input validator for pmg-stakeholder-alignment-one-pager."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
  "id": "266",
  "slug": "pmg-stakeholder-alignment-one-pager",
  "title": "Writing One-Page Executive Proposals for Cross-Team Alignment",
  "description": "Crafts crisp, scannable one-page executive proposals (inspired by Amazon 1-pagers and Minto Pyramid Principle) to secure leadership buy-in, headcount, or cross-team alignment before heavy investment.",
  "category": "Product Management & Agile",
  "language": "en",
  "nd30Compliant": false,
  "inputsRequired": [
    {
      "field": "Decision Ask & Approvers",
      "detail": "Exact approval needed (budget, headcount, priority swap, go/no-go) and who holds decision authority."
    },
    {
      "field": "Problem & Opportunity Sizing",
      "detail": "Customer pain, market/revenue impact, and supporting data points."
    },
    {
      "field": "Proposed Path & Resource Cost",
      "detail": "High-level approach, timeline, team appetite, and cross-team dependencies."
    },
    {
      "field": "Key Risks & Trade-Offs",
      "detail": "What gets delayed if approved, plus top execution or market risks."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Define the Exact Decision Ask",
      "actions": [
        "Write a 2-line header: Proposal Title, Author/DRI, Decision Needed By [Date], and Approvers.",
        "State the exact decision requested (e.g., 'Approve 2 engineers for 6 weeks in Q3 by deferring Feature X')."
      ]
    },
    {
      "stepTitle": "Draft the Answer-First Executive Summary",
      "actions": [
        "Summarize the recommendation, expected impact, and required investment in one tight paragraph.",
        "Ensure a reader who stops after paragraph 1 still understands the full bet."
      ]
    },
    {
      "stepTitle": "Prove the Problem and Why Now",
      "actions": [
        "Present 3 to 4 high-signal metrics or customer evidence points showing why inaction is costly.",
        "Connect the proposal directly to company-level OKRs or strategic priorities."
      ]
    },
    {
      "stepTitle": "Show Options, Cost, and Opportunity Cost",
      "actions": [
        "Include a compact 3-row comparison table: Option A (Do Nothing), Option B (Recommended), Option C (Alternative).",
        "Explicitly state what existing work will be paused or deprioritized to fund this proposal."
      ]
    },
    {
      "stepTitle": "Highlight Risks and Next Milestone",
      "actions": [
        "List top 2 to 3 risks with concrete mitigations (e.g., 'Mitigate via 2-week concierge test before backend build').",
        "Close with the immediate next step and check-in date if approved."
      ]
    }
  ],
  "rules": [
    "500-to-700 Word Ceiling: If it does not fit on one page, tighten the prose rather than shrinking font size.",
    "Explicit Trade-Off Rule: Every resource request must name what is NOT being done in exchange.",
    "No Jargon or Hype: Replace 'game-changing synergy' with concrete numbers ('reduces onboarding drop-off by ~12%').",
    "Pre-Read First: Distribute at least 24 hours before any decision meeting so live time focuses on debate, not reading."
  ],
  "pitfalls": [
    "Burying the actual ask on page 3 after a long chronological backstory.",
    "Claiming 'no extra cost' when the initiative actually consumes shared design, QA, or ops bandwidth.",
    "Omitting the 'Do Nothing' baseline, making impact claims impossible to evaluate.",
    "Writing a wish-list without named owners, timeline, or measurable success criteria."
  ],
  "checklist": [
    "Scannable 1-page executive proposal (500-700 words) with clear Decision Ask header.",
    "Evidence-backed Problem & Why Now section tied to company OKRs.",
    "3-option comparison table including Opportunity Cost and Risk Mitigations.",
    "Clear next milestone and named DRI upon approval."
  ]
}""")


def build_template() -> Dict[str, str]:
    """Create starter JSON keyed by every required field."""
    return {item["field"]: "" for item in SKILL_SPEC["inputsRequired"]}


def validate_payload(payload: Dict[str, Any]) -> Dict[str, Any]:
    """Validate input JSON against required fields."""
    missing: List[str] = []
    present: List[str] = []
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        val = payload.get(field)
        if val is None or (isinstance(val, str) and not val.strip()):
            missing.append(field)
        else:
            present.append(field)
    total = len(SKILL_SPEC["inputsRequired"])
    score = round((len(present) / total) * 100, 1) if total else 100.0
    return {
        "skill": SKILL_SPEC["slug"],
        "ready": len(missing) == 0,
        "readinessPercent": score,
        "presentFields": present,
        "missingFields": missing,
    }


def render_runbook(payload: Dict[str, Any]) -> str:
    """Render structured Markdown runbook from supplied inputs."""
    lines = [
        f"# Runbook: [{SKILL_SPEC['id']}] {SKILL_SPEC['title']}",
        f"- Category: {SKILL_SPEC['category']}",
        "",
        "## Provided Inputs",
    ]
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        lines.append(f"- **{field}**: {payload.get(field, '<missing>')}")
    lines.append("")
    lines.append("## Workflow Steps")
    for idx, step in enumerate(SKILL_SPEC["workflowSteps"], start=1):
        lines.append(f"{idx}. **{step['stepTitle']}**")
        for act in step["actions"]:
            lines.append(f"   - {act}")
    lines.append("")
    lines.append("## Checklist")
    for chk in SKILL_SPEC["checklist"]:
        lines.append(f"- [ ] {chk}")
    return "\n".join(lines)


def export_markdown_report(payload: Dict[str, Any], out_path: Path) -> None:
    """Write a complete Markdown audit and checklist report to disk."""
    validation = validate_payload(payload)
    sections = [
        render_runbook(payload),
        "",
        "## Readiness Assessment",
        f"- Ready: {validation['ready']}",
        f"- Readiness Score: {validation['readinessPercent']}%",
        f"- Missing Fields: {', '.join(validation['missingFields']) or 'None'}",
        "",
        "## Key Rules & Guardrails",
    ]
    for rule in SKILL_SPEC["rules"]:
        sections.append(f"- {rule}")
    sections.append("")
    sections.append("## Common Pitfalls")
    for pitfall in SKILL_SPEC["pitfalls"]:
        sections.append(f"- {pitfall}")
    out_path.write_text("\n".join(sections) + "\n", encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser(description=f"Runner for {SKILL_SPEC['slug']}")
    parser.add_argument("--info", action="store_true")
    parser.add_argument("--checklist", action="store_true")
    parser.add_argument("--template", metavar="FILE")
    parser.add_argument("--validate", metavar="FILE")
    parser.add_argument("--runbook", metavar="FILE")
    args = parser.parse_args()

    if args.template:
        out_path = Path(args.template)
        out_path.write_text(json.dumps(build_template(), indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"Wrote starter input template to {out_path}")
        return 0
    if args.validate:
        data = json.loads(Path(args.validate).read_text(encoding="utf-8"))
        report = validate_payload(data)
        print(json.dumps(report, indent=2, ensure_ascii=False))
        return 0 if report["ready"] else 2
    if args.runbook:
        data = json.loads(Path(args.runbook).read_text(encoding="utf-8"))
        print(render_runbook(data))
        return 0
    if args.checklist:
        for idx, chk in enumerate(SKILL_SPEC["checklist"], start=1):
            print(f"{idx}. [ ] {chk}")
        return 0

    print(json.dumps({
        "id": SKILL_SPEC["id"],
        "slug": SKILL_SPEC["slug"],
        "title": SKILL_SPEC["title"],
        "category": SKILL_SPEC["category"],
        "requiredInputCount": len(SKILL_SPEC["inputsRequired"]),
        "workflowStepCount": len(SKILL_SPEC["workflowSteps"]),
    }, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
