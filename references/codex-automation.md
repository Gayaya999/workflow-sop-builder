# Codex Automation Handoff

Use this reference when a SOP should be connected to Codex automation, recurring runs, monitors, reminders, or proactive follow-ups.

## Core Principle

Separate three layers:

- **SOP**: How the work is done.
- **Automation handoff**: What Codex needs to run it safely on a schedule or later follow-up.
- **Automation creation**: The actual Codex automation should be created only when the user explicitly asks or confirms.

Do not imply that documenting a SOP automatically creates a running automation.

## Choose the Automation Shape

Use **thread follow-up** when:

- The user wants this conversation to wake up later and continue.
- The work is a reminder, check-in, draft continuation, review prompt, or short follow-up.
- The task depends on the current conversation context.

Use **detached workspace job** when:

- The task should run against one or more workspace folders.
- The job needs files, tests, scripts, repository state, generated reports, or repeatable local context.
- The user wants a recurring monitor, scheduled analysis, batch creation, or periodic workflow execution.

If neither fits, keep the output as a SOP plus a reusable prompt.

## Required Fields

Collect these before proposing automation:

- **Name**: Short human-readable automation name.
- **Purpose**: What business result the automation should produce.
- **Schedule/trigger**: Human-readable timing or condition. Do not show raw scheduler syntax to the user.
- **Workspace path(s)**: Absolute folder paths if the job needs local files.
- **Execution context**: Current thread, local workspace, or isolated worktree.
- **Prompt**: Self-contained task instructions that include inputs, constraints, output expectations, and reporting format.
- **Setup**: Dependencies, accounts, environment variables, credentials, browser sessions, files, or templates required before the automation can run.
- **Approval gates**: Actions that require user confirmation.
- **Completion report**: What Codex should report after each run.
- **Status**: Active now or saved paused.

## Safety Rules

- Keep prompts self-contained; do not rely on the previous chat.
- Put irreversible actions, external publishing, payments, customer messages, production changes, and platform-policy-sensitive actions behind approval.
- Never ask the user to paste secrets. Say what credential or authenticated session is required.
- If a website requires login or interactive browser access, mark it as a setup/access requirement.
- If the workflow requires changing live systems, prefer a draft/report mode first.
- If the user wants a recurring job but the schedule, workspace, or verification is unclear, ask before proposing creation.

## Handoff Template

````markdown
## Codex Automation Handoff

- **Automation intent**: [Recurring run, monitor, reminder, or thread follow-up.]
- **Recommended Codex automation type**: [Thread follow-up or detached workspace job.]
- **Name**: [Short name.]
- **Schedule/trigger**: [Human-readable schedule or trigger.]
- **Workspace**: [Absolute path(s), or "Not required."]
- **Execution context**: [Current thread, local workspace, or worktree.]
- **Status**: [Active after confirmation, or paused until reviewed.]

### Self-contained automation prompt

```text
[Task instructions.]

Inputs:
[Inputs and where Codex should find them.]

Constraints:
[Safety, permissions, platform, style, and approval gates.]

Expected output:
[Report, files, PR, summary, checklist, or other deliverable.]

Completion report:
[What Codex should report to the user.]
```

### Required setup
- [Dependency, account, path, environment variable, browser session, or "None."]

### Approval gates
- [Action that requires confirmation.]
````

## Example: Ecommerce Daily Listing Prep

````markdown
## Codex Automation Handoff

- **Automation intent**: Daily workspace job that prepares product listing drafts.
- **Recommended Codex automation type**: Detached workspace job.
- **Name**: Daily AliExpress Listing Prep
- **Schedule/trigger**: Every weekday morning after the operator has exported source product candidates.
- **Workspace**: /absolute/path/to/ecommerce-ops
- **Execution context**: Local workspace.
- **Status**: Paused until source files and image tools are confirmed.

### Self-contained automation prompt

```text
Prepare today's product listing drafts from the source candidate sheet.

Inputs:
- Candidate products from /absolute/path/to/ecommerce-ops/input/candidates.xlsx
- Listing template from /absolute/path/to/ecommerce-ops/templates/listing-template.md
- Image style rules from /absolute/path/to/ecommerce-ops/templates/image-style.md

Constraints:
- Do not publish listings.
- Do not log in to supplier or marketplace accounts.
- Flag policy-sensitive, trademarked, or uncertain products for human review.

Expected output:
- Draft listing files in /absolute/path/to/ecommerce-ops/output/YYYY-MM-DD/
- A review report summarizing accepted, rejected, and needs-review products.

Completion report:
- Number of products processed
- Output folder
- Items requiring human approval
- Blockers or missing inputs
```

### Required setup
- Confirm input/export folder.
- Confirm listing template.
- Confirm image generation tool and allowed usage.

### Approval gates
- Publishing to AliExpress.
- Contacting suppliers.
- Using paid image-generation credits.
````
