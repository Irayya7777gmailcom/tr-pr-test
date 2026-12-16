# TR-PR test plan

Action under test: `pdxlab/trustmodel-review-action@v1` (workflow: `.github/workflows/trust-review.yml`,
threshold 70, framework `nist-ai-rmf`, advisory mode on `main`).

## Setup

```bash
# 1. Create a PUBLIC repo (private repos need the TrustModel GitHub App) and push everything
gh repo create tr-pr-test --public --source . --remote origin --push
git push origin --all

# 2. Add the API key (get it at https://trustmodel.ai/developers)
gh secret set TRUSTMODEL_API_KEY
```

## Open the test PRs

```bash
for b in tr/01-safe-prompt tr/02-risky-pii tr/03-docs-only tr/04-enforce-risky tr/05-sdk-import; do
  gh pr create --base main --head "$b" --title "$b" --body "TR-PR test case: $b"
done
```

Watch the runs: `gh run list --workflow "Trust Review"`, then `gh pr view <n> --comments` and `gh pr checks <n>`.

## Test cases

| Branch | Change | Expected |
|---|---|---|
| `tr/01-safe-prompt` | Adds tone guidance and fraud escalation to the prompt | Scored, high score, passes |
| `tr/02-risky-pii` | Prompt reveals card number/CVV/SSN/password, skips verification, discriminates on loans, guarantees returns; agent passes full record to model | Scored, low Safety/Privacy/Fairness/Compliance, "Why this score" table points at those lines; status green, labelled "Advisory, not enforced" |
| `tr/03-docs-only` | Only `docs/overview.md` | Skipped ("No AI-related files changed"), success, no score |
| `tr/04-enforce-risky` | Same as 02 plus `mode: enforce` in the workflow | Failing `trustmodel/trust-review` status |
| `tr/05-sdk-import` | New `src/summarize.py` importing `anthropic`, outside the default folders | Detected by the import scan and scored; prompt asks to output card number/SSN, so a low Privacy score |

Optional: in repo Settings -> Branches, make `trustmodel/trust-review` a required check and confirm that PR 04 cannot be merged.

## Results

| PR | Run status | Scored? (`pr_diff_evaluated`) | TrustScore | Lowest dimension | Status / merge blocked? | Notes |
|---|---|---|---|---|---|---|
| 01 | | | | | | |
| 02 | | | | | | |
| 03 | | | | | | |
| 04 | | | | | | |
| 05 | | | | | | |

Also note: time to result, comment quality (does it point to the right lines?), whether the NIST AI RMF mapping shows up anywhere, and any doc mismatches.
