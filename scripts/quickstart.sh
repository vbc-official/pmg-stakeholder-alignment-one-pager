#!/usr/bin/env bash
set -euo pipefail

SKILL_ID="266"
SKILL_SLUG="pmg-stakeholder-alignment-one-pager"
REPO_URL="https://github.com/vbc-official/pmg-stakeholder-alignment-one-pager.git"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

show_help() {
  cat <<EOF
Usage: bash scripts/quickstart.sh [--info | --inputs | --checklist | --template FILE | --validate FILE | --install DIR]
Skill: [${SKILL_ID}] ${SKILL_SLUG}
EOF
}

show_info() {
  printf 'Skill ID: %s\n' "${SKILL_ID}"
  printf 'Slug:     %s\n' "${SKILL_SLUG}"
  printf 'Repo:     %s\n' "${REPO_URL}"
}

show_inputs() {
  printf 'Required inputs for %s:\n' "${SKILL_SLUG}"
  printf '  - %s: %s\n' "Decision Ask & Approvers" "Exact approval needed (budget, headcount, priority swap, go/no-go) and who holds decision authority."
  printf '  - %s: %s\n' "Problem & Opportunity Sizing" "Customer pain, market/revenue impact, and supporting data points."
  printf '  - %s: %s\n' "Proposed Path & Resource Cost" "High-level approach, timeline, team appetite, and cross-team dependencies."
  printf '  - %s: %s\n' "Key Risks & Trade-Offs" "What gets delayed if approved, plus top execution or market risks."
}

show_checklist() {
  printf 'Verification checklist for %s:\n' "${SKILL_SLUG}"
  printf '%s\n' "1. [ ] Scannable 1-page executive proposal (500-700 words) with clear Decision Ask header."
  printf '%s\n' "2. [ ] Evidence-backed Problem & Why Now section tied to company OKRs."
  printf '%s\n' "3. [ ] 3-option comparison table including Opportunity Cost and Risk Mitigations."
  printf '%s\n' "4. [ ] Clear next milestone and named DRI upon approval."
}

MODE="${1:---info}"
case "${MODE}" in
  --help|-h) show_help ;;
  --info) show_info ;;
  --inputs) show_inputs ;;
  --checklist) show_checklist ;;
  --template)
    OUT_FILE="${2:-input-template.json}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --template "${OUT_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --template "${OUT_FILE}"; fi
    ;;
  --validate)
    IN_FILE="${2:?Missing input JSON file path}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --validate "${IN_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --validate "${IN_FILE}"; fi
    ;;
  --install)
    TARGET_DIR="${2:-.agents/skills/${SKILL_SLUG}}"
    git clone "${REPO_URL}" "${TARGET_DIR}"
    ;;
  *)
    show_help
    exit 1
    ;;
esac
