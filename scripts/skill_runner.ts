import fs from "node:fs";
import path from "node:path";

export interface SkillInputSpec {
  field: string;
  detail: string;
}

export interface WorkflowStepSpec {
  stepTitle: string;
  actions: string[];
}

export interface SkillSpecification {
  id: string;
  slug: string;
  title: string;
  description: string;
  category: string;
  language: string;
  inputsRequired: SkillInputSpec[];
  workflowSteps: WorkflowStepSpec[];
  rules: string[];
  pitfalls: string[];
  checklist: string[];
}

export interface ValidationSummary {
  slug: string;
  ready: boolean;
  readinessPercent: number;
  presentFields: string[];
  missingFields: string[];
}

export const SKILL_SPEC: SkillSpecification = {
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
};

export function createInputTemplate(): Record<string, string> {
  const template: Record<string, string> = {};
  for (const item of SKILL_SPEC.inputsRequired) {
    template[item.field] = "";
  }
  return template;
}

export function validateSkillInput(payload: Record<string, unknown>): ValidationSummary {
  const presentFields: string[] = [];
  const missingFields: string[] = [];
  for (const item of SKILL_SPEC.inputsRequired) {
    const raw = payload[item.field];
    const hasValue = raw !== undefined && raw !== null && String(raw).trim().length > 0;
    if (hasValue) presentFields.push(item.field);
    else missingFields.push(item.field);
  }
  const total = SKILL_SPEC.inputsRequired.length;
  const readinessPercent = total > 0 ? Math.round((presentFields.length / total) * 1000) / 10 : 100;
  return { slug: SKILL_SPEC.slug, ready: missingFields.length === 0, readinessPercent, presentFields, missingFields };
}

function runCli(): void {
  const args = process.argv.slice(2);
  if (args.includes("--checklist")) {
    console.log(SKILL_SPEC.checklist.map((item, idx) => `${idx + 1}. [ ] ${item}`).join("\n"));
    return;
  }
  const tplIdx = args.indexOf("--template");
  if (tplIdx !== -1 && args[tplIdx + 1]) {
    const outPath = path.resolve(args[tplIdx + 1]);
    fs.writeFileSync(outPath, JSON.stringify(createInputTemplate(), null, 2) + "\n", "utf8");
    console.log("Wrote template:", outPath);
    return;
  }
  const valIdx = args.indexOf("--validate");
  if (valIdx !== -1 && args[valIdx + 1]) {
    const parsed = JSON.parse(fs.readFileSync(path.resolve(args[valIdx + 1]), "utf8")) as Record<string, unknown>;
    const result = validateSkillInput(parsed);
    console.log(JSON.stringify(result, null, 2));
    if (!result.ready) process.exitCode = 2;
    return;
  }
  console.log(JSON.stringify({
    id: SKILL_SPEC.id,
    slug: SKILL_SPEC.slug,
    title: SKILL_SPEC.title,
    category: SKILL_SPEC.category,
    inputs: SKILL_SPEC.inputsRequired.map((x) => x.field),
  }, null, 2));
}

if (process.argv[1] && process.argv[1].endsWith("skill_runner.ts")) {
  runCli();
}
