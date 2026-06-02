# Interactive Workflow Builder

Use this guide when the user wants a step-by-step interface or wants to provide websites, local paths, files, folders, screenshots, examples, or templates for workflow creation. If the user specifically asks for Plan Mode, selectable questions, guided cards, autonomous selection, or autofill, use `plan-mode-wizard.md` as the interaction style and this file as the stage checklist.

## Interaction Contract

- Ask one stage at a time.
- Keep each prompt short and concrete.
- After each answer, summarize what is now known and what remains unknown.
- Accept "skip", "unknown", "not sure", or "assume a default" without blocking.
- Autofill fields from user answers and inspected source materials when confidence is high; mark inferred fields as assumptions.
- Do not generate the final SOP until the goal, inputs, outputs, automation boundary, and verification method are clear enough. If Codex automation is desired, also collect schedule/trigger, workspace, and reporting expectations.
- If the user provides a source, inspect it when possible before asking them to explain it manually.

## Stage 1: Goal

Ask:

```markdown
What workflow do you want to turn into an automation-ready SOP, and what should the final output be?
```

Capture:

- Workflow name
- Business goal
- Trigger/frequency
- Final deliverable
- Audience or receiver

## Stage 2: Source Materials

Ask:

```markdown
Please provide any materials that define the workflow:
- Website URLs
- Local file or folder paths
- Screenshots/images
- Existing templates/checklists
- Example inputs and example outputs
- Notes describing how you currently do the work
```

Handle sources as follows:

- **Website URL**: Browse or inspect the page when tools and permissions allow. If blocked by login, anti-bot, network limits, or missing credentials, ask the user to paste the relevant page text or upload screenshots.
- **Local file path**: Read the file when accessible. Use file type appropriate tools for documents, spreadsheets, images, code, or text.
- **Local folder path**: List the folder first, then read only relevant files. Do not bulk-load large directories.
- **Screenshot/image**: Extract visible fields, workflow states, UI actions, and constraints.
- **Template/example**: Treat as evidence for required fields, output format, quality bar, and acceptance criteria.
- **Credential or secret**: Never ask the user to paste secrets. Mark the step as requiring user-provided authenticated access or manual operation.

Summarize sources in this format:

```markdown
Source map:
- [source]: [what it appears to define]
- [source]: [relevant fields, constraints, or examples found]

Access limits:
- [blocked/unavailable/private source and what is needed instead]
```

## Stage 3: Current Workflow

Ask:

```markdown
Walk me through how you do this today from start to finish. Rough notes are fine.
```

Capture:

- Current steps
- Tools and tabs opened
- Repeated manual work
- Decisions made from experience
- Copy/paste or format conversion steps
- Review, approval, or publishing steps

## Stage 4: Automation Boundary

Ask:

```markdown
Which parts should the agent automate, which parts should it only prepare for your approval, and which parts must stay manual?
```

Classify every major step as:

- Automate
- Assist
- Ask approval
- Manual only
- Do not automate

Put account login, payments, production publishing, irreversible edits, customer communication, and policy-sensitive actions behind explicit approval unless the user gives a safer rule.

## Stage 5: Tools and Constraints

Ask:

```markdown
What platforms, accounts, tools, file locations, style rules, compliance limits, or platform policies must the SOP respect?
```

Capture:

- Systems and URLs
- Local paths and output locations
- Required tools or models
- File naming rules
- Data sensitivity
- Platform policies
- Time or volume targets
- Required human approvals

## Stage 6: Verification

Ask:

```markdown
How should the agent prove the workflow is complete and correct?
```

Capture:

- Acceptance criteria
- Required evidence
- Screenshots, logs, links, files, reports, or checklists
- Review owner
- Retry/escalation rule

## Optional Stage 7: Codex Automation

Use this stage when the user wants the workflow connected to Codex automation, scheduled runs, recurring checks, reminders, monitors, or proactive follow-ups.

Ask:

```markdown
Should this become a Codex automation? If yes, tell me:
- When should it run or what should trigger it?
- Which workspace/folder should Codex use?
- Should it continue this thread later, or run as a detached workspace job?
- What should Codex report back when it finishes?
```

Capture:

- Automation kind: thread follow-up or detached workspace run
- Human-readable schedule or trigger
- Workspace path(s)
- Required setup steps
- Expected report destination
- Whether the automation should start active or paused
- Any actions that require approval instead of autonomous execution

## Final Confirmation Before SOP

Before generating the SOP, give a short summary:

```markdown
Here is what I will build into the SOP:
- Goal:
- Sources:
- Automatable steps:
- Approval-gated steps:
- Final output:
- Verification:
- Codex automation target:

I will proceed with these assumptions:
- [assumption]
```

If the user confirms or the missing pieces are low risk, generate the SOP. If a missing piece affects safety, ask only that question.
