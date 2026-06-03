# Automation Decision Matrix

Use this reference when deciding which parts of a workflow should be automated, assisted, approval-gated, or left manual.

## Step Classification

Classify every step using one of four labels:

| Label | Use When | Agent Role | Human Role |
|-------|----------|------------|------------|
| Automate | The step is repetitive, reversible or low-risk, tool-accessible, and objectively verifiable. | Execute the step and verify output. | Review exceptions only. |
| Assist | The step benefits from AI drafting, summarizing, comparing, or preparing but still needs human judgment. | Prepare options, drafts, analysis, or checklists. | Decide, edit, approve, or reject. |
| Human Approval Required | The step has external side effects, money, publishing, account access, legal/compliance risk, production impact, or reputational stakes. | Prepare the action and pause. | Confirm before execution. |
| Do Not Automate | The step is unsafe, unauthorized, vague, outside tool access, or depends on private judgment the user has not expressed. | Ask questions or mark as manual. | Perform outside the workflow. |

## Scoring

Score each step from 1 to 5:

| Score | Automation Potential | Impact If Automated | Risk If Broken |
|-------|----------------------|---------------------|----------------|
| 1 | Mostly human judgment | Small time savings | Low consequence |
| 3 | Partially repeatable | Noticeable savings | Recoverable issue |
| 5 | Deterministic and tool-accessible | Large savings or quality gain | Severe consequence |

Prioritize:

- Phase 1: high potential, high impact, low risk.
- Phase 2: medium risk or mixed judgment steps with human checkpoints.
- Phase 3: high-risk steps only after draft mode, review gates, and rollback paths exist.

## Common Automation Targets

- Collecting inputs from known files, forms, sheets, folders, URLs, or notes.
- Renaming, formatting, converting, and organizing files.
- Summarizing source material into structured notes.
- Drafting scripts, product listings, posts, reports, briefs, or checklists.
- Comparing outputs against acceptance criteria.
- Creating review reports with “approved / needs review / blocked” categories.

## Common Human Checkpoints

- Publishing content to public platforms.
- Sending messages to customers, partners, employers, or public audiences.
- Spending money, buying credits, or triggering paid usage.
- Deleting, overwriting, or moving important files.
- Logging into accounts or changing account settings.
- Legal, medical, financial, HR, compliance, or brand-sensitive judgment.
- Taste, positioning, strategy, and final editorial calls.

## Output Pattern

Use this Markdown table when the workflow is complex:

```markdown
| Step | Current Action | Classification | Why | Automation Score | Impact Score | Risk Score | Recommended Handling |
|------|----------------|----------------|-----|------------------|--------------|------------|----------------------|
| 1 | [Action] | Automate / Assist / Human Approval / Do Not Automate | [Reason] | [1-5] | [1-5] | [1-5] | [Instruction] |
```

## Decision Rules

- Do not call a workflow “automated” if the user still has to manually orchestrate every step.
- Do not hide a human approval point inside generic wording like “review if needed.” State exactly when to pause.
- Prefer a smaller reliable automation over a broad fragile one.
- If the user is new to Codex, produce one clear handoff prompt before proposing scripts or recurring automations.
