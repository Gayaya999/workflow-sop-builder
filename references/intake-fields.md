# Workflow Intake Fields

Use this checklist to decide whether the user's workflow description is complete enough to convert into an SOP. Ask only for fields that materially affect execution.

## Required Fields

- **Workflow name**: A short label for the process.
- **Goal**: The outcome the workflow must achieve.
- **Trigger**: The event, schedule, request, or condition that starts the workflow.
- **Current steps**: The actual sequence used today, including manual workarounds.
- **Inputs**: Files, links, tickets, datasets, prompts, credentials, system state, or other starting context.
- **Source materials**: Websites, local file paths, directories, screenshots, examples, templates, exported records, or pasted notes that show the real workflow.
- **Outputs**: Deliverables, changed systems, reports, messages, commits, PRs, documents, or decisions.
- **Tools/systems**: Apps, CLIs, repos, APIs, documents, SaaS tools, databases, or communication channels involved.
- **Success criteria**: How the user knows the workflow is complete and correct.
- **Constraints**: Time, compliance, permissions, platform, format, style, budget, or stakeholder constraints.

## Conditional Fields

Ask for these when the workflow implies them:

- **Decision points**: Branches, thresholds, approvals, or judgment calls.
- **Owners and reviewers**: Humans responsible for inputs, approvals, or final signoff.
- **Failure modes**: Known breakages, unavailable systems, bad data, rejected outputs, or partial completion.
- **Rollback or recovery**: How to undo, retry, or escalate safely.
- **Frequency and volume**: How often the workflow runs and how many items it handles.
- **Confidentiality**: Data sensitivity, private credentials, customer data, regulated information, or sharing limits.
- **Existing artifacts**: Templates, scripts, checklists, examples, previous outputs, or source-of-truth docs.
- **Automation boundary**: Steps that may be automated, steps that need confirmation, and steps that must remain human-owned.
- **Access limits**: Login walls, unavailable URLs, restricted local paths, private customer data, credentials, or systems requiring user operation.

## Minimal Follow-Up Pattern

When critical fields are missing, ask in this shape:

```markdown
I can build the SOP, but I need a few details first:

1. What is the exact goal and final output?
2. What inputs or source files does the agent start from?
3. Do you have websites, local paths, screenshots, templates, or examples I should inspect?
4. What tools/systems may the agent use?
5. How should the agent verify success?
6. Are there approval, security, or rollback constraints?
```

Remove any question already answered by the user. Add domain-specific questions only when they affect execution.
