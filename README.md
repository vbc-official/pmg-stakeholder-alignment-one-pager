# Writing One-Page Executive Proposals for Cross-Team Alignment (Viết đề xuất điều hành một trang (One-Pager) tạo đồng thuận liên phòng ban)

> **Category / Danh mục:** Product Management & Agile | **Repository:** `vbc-official/pmg-stakeholder-alignment-one-pager` | **License:** MIT

- **EN:** Crafts crisp, scannable one-page executive proposals (inspired by Amazon 1-pagers and Minto Pyramid Principle) to secure leadership buy-in, headcount, or cross-team alignment before heavy investment.
- **VI:** **Viết đề xuất điều hành một trang (One-Pager) tạo đồng thuận liên phòng ban** - Soạn thảo bản đề xuất một trang sắc bén, dễ đọc lướt theo phong cách Amazon 1-pager và nguyên lý Kim tự tháp Minto để thuyết phục lãnh đạo, xin nhân sự hoặc đồng thuận liên nhóm trước khi đầu tư lớn.

---

## 1. Overview & Core Capabilities / Tổng quan & Chức năng

This bilingual SEO skill equips AI agents and practitioners with a complete, repeatable execution workflow for **Writing One-Page Executive Proposals for Cross-Team Alignment** (**Viết đề xuất điều hành một trang (One-Pager) tạo đồng thuận liên phòng ban**):
1. **Input Schema Enforcement / Kiểm tra đầu vào:** Validates 4 required input fields before execution begins.
2. **Structured 5-Step Workflow / Quy trình 5 bước chuẩn:** Guides execution from discovery and standards checks through final deliverable generation.
3. **Guardrails & Quality Gate / Kiểm soát chất lượng:** Enforces domain rules, highlights common failure modes, and provides a 4-item verification checklist.

## 2. When to Use & Sample Prompts / Khi nào sử dụng & Câu lệnh mẫu

- Pitching a new product bet, pivot, or cross-functional initiative to executives or VP stakeholders.
- Resolving strategic disagreement across Product, Sales, Engineering, and Finance in an async pre-read.
- Requesting dedicated engineering capacity or budget before investing weeks in a full PRD.
- Summarizing a complex multi-team dependency into a clear yes/no decision ask.

**Sample Prompts (EN / VI):**
- *"Use `pmg-stakeholder-alignment-one-pager` to execute Writing One-Page Executive Proposals for Cross-Team Alignment for my current project."*
- *"Áp dụng skill `pmg-stakeholder-alignment-one-pager` (Viết đề xuất điều hành một trang (One-Pager) tạo đồng thuận liên phòng ban) cho dự án hiện tại và xuất checklist nghiệm thu."*
- *"Generate the required input template and verification checklist for Writing One-Page Executive Proposals for Cross-Team Alignment."*

## 3. Core Principles & Standards / Nguyên tắc & Tiêu chuẩn

- Lead with the recommendation and the decision ask (Pyramid Principle) so busy executives know the point in 15 seconds.
- Keep the entire proposal under 500 to 700 words (one printed page); move raw tables to an appendix if needed.
- Quantify both the upside opportunity and the true cost/opportunity-cost of doing it now.
- Present explicit alternatives considered and why they were rejected to preempt predictable objections.

## 4. Required Inputs / Dữ liệu đầu vào

| Input Field | Requirement & Format |
| :--- | :--- |
| **Decision Ask & Approvers** | Exact approval needed (budget, headcount, priority swap, go/no-go) and who holds decision authority. |
| **Problem & Opportunity Sizing** | Customer pain, market/revenue impact, and supporting data points. |
| **Proposed Path & Resource Cost** | High-level approach, timeline, team appetite, and cross-team dependencies. |
| **Key Risks & Trade-Offs** | What gets delayed if approved, plus top execution or market risks. |

**Sample JSON Payload (`input.json`):**
```json
{
  "Decision Ask & Approvers": "<Exact approval needed (budget, headcount, priori>",
  "Problem & Opportunity Sizing": "<Customer pain, market/revenue impact, and suppor>",
  "Proposed Path & Resource Cost": "<High-level approach, timeline, team appetite, an>",
  "Key Risks & Trade-Offs": "<What gets delayed if approved, plus top executio>"
}
```

## 5. Step-by-Step Workflow / Quy trình thực hiện từng bước

### Step 1: Define the Exact Decision Ask
  - Write a 2-line header: Proposal Title, Author/DRI, Decision Needed By [Date], and Approvers.
  - State the exact decision requested (e.g., 'Approve 2 engineers for 6 weeks in Q3 by deferring Feature X').

### Step 2: Draft the Answer-First Executive Summary
  - Summarize the recommendation, expected impact, and required investment in one tight paragraph.
  - Ensure a reader who stops after paragraph 1 still understands the full bet.

### Step 3: Prove the Problem and Why Now
  - Present 3 to 4 high-signal metrics or customer evidence points showing why inaction is costly.
  - Connect the proposal directly to company-level OKRs or strategic priorities.

### Step 4: Show Options, Cost, and Opportunity Cost
  - Include a compact 3-row comparison table: Option A (Do Nothing), Option B (Recommended), Option C (Alternative).
  - Explicitly state what existing work will be paused or deprioritized to fund this proposal.

### Step 5: Highlight Risks and Next Milestone
  - List top 2 to 3 risks with concrete mitigations (e.g., 'Mitigate via 2-week concierge test before backend build').
  - Close with the immediate next step and check-in date if approved.

## 6. Rules, Formulas & Guardrails / Quy tắc & Định mức kiểm soát

- 500-to-700 Word Ceiling: If it does not fit on one page, tighten the prose rather than shrinking font size.
- Explicit Trade-Off Rule: Every resource request must name what is NOT being done in exchange.
- No Jargon or Hype: Replace 'game-changing synergy' with concrete numbers ('reduces onboarding drop-off by ~12%').
- Pre-Read First: Distribute at least 24 hours before any decision meeting so live time focuses on debate, not reading.

## 7. Common Pitfalls & Verification Checklist / Lỗi thường gặp & Checklist nghiệm thu

### Common Pitfalls to Avoid
- [!] Burying the actual ask on page 3 after a long chronological backstory.
- [!] Claiming 'no extra cost' when the initiative actually consumes shared design, QA, or ops bandwidth.
- [!] Omitting the 'Do Nothing' baseline, making impact claims impossible to evaluate.
- [!] Writing a wish-list without named owners, timeline, or measurable success criteria.

### Verification Checklist
- [ ] Scannable 1-page executive proposal (500-700 words) with clear Decision Ask header.
- [ ] Evidence-backed Problem & Why Now section tied to company OKRs.
- [ ] 3-option comparison table including Opportunity Cost and Risk Mitigations.
- [ ] Clear next milestone and named DRI upon approval.

## 8. Installation & Repository Layout / Hướng dẫn Cài đặt & Cấu trúc Kho

### Quick Install / Cài đặt nhanh
```bash
git clone https://github.com/vbc-official/pmg-stakeholder-alignment-one-pager.git
```

- **Antigravity Plugin:** Copy this repository into `%USERPROFILE%\.gemini\config\plugins\pmg-stakeholder-alignment-one-pager` (Windows) or `~/.gemini/config/plugins/pmg-stakeholder-alignment-one-pager` (macOS/Linux).
- **Standalone Skill (Antigravity / Claude Code / Codex / Cursor / Gemini CLI):** Copy `skills/pmg-stakeholder-alignment-one-pager/` into `.agents/skills/pmg-stakeholder-alignment-one-pager` or `.claude/skills/pmg-stakeholder-alignment-one-pager`.

### Repository Layout / Cấu trúc tệp
```text
pmg-stakeholder-alignment-one-pager/
├── SKILL.md                              # Bilingual EN/VI agent instruction specification
├── skills/pmg-stakeholder-alignment-one-pager/SKILL.md         # Plugin-compatible skill path
├── plugin.json                           # Antigravity plugin manifest
├── README.md                             # Bilingual EN/VI user & SEO guide
└── assets/icon.svg
```

## License / Giấy phép

MIT License - Copyright (c) 2026 Vietnam Enterprise Community Development Co., Ltd. (VBC).
