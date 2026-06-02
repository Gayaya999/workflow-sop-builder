# Plan Mode Wizard

Use this reference when the user wants to "open" the skill as an interactive tool, use Plan Mode, answer questions one by one, choose from options, upload/provide sources, or let the agent autofill workflow fields.

## Operating Contract

- Run as a staged wizard, not a long questionnaire.
- Ask exactly one decision question per turn when the host supports structured Plan Mode input.
- Prefer structured choice cards with 2-3 meaningful options. Put the recommended option first and label it as recommended.
- Let the user provide a custom answer or additional details when the host supports free-form input.
- After each answer, update the Workflow Profile and briefly state what was autofilled.
- Do not ask for fields that can be safely inferred from source materials or prior answers.
- Ask only when the answer changes the SOP, automation handoff, safety boundary, or verification criteria.
- If structured Plan Mode input is unavailable, emulate the same flow with one concise plain-text question at a time.

## Workflow Profile

Maintain this profile throughout the wizard. Treat it as working state, not final output.

```markdown
## Workflow Profile

- Workflow name:
- Business goal:
- Trigger/frequency:
- Final deliverable:
- Source materials:
- Current workflow summary:
- Tools/platforms:
- Local paths/workspace:
- Automation boundary:
- Approval gates:
- Output format:
- Acceptance criteria:
- Verification evidence:
- Codex automation target:
- Schedule/trigger:
- Completion report:
- Assumptions:
- Unknowns:
```

Autofill policy:

- **Confirmed**: The user explicitly said it.
- **Inferred**: The agent derived it from source materials or context. Include it as an assumption until confirmed.
- **Defaulted**: The agent chose a recommended default because the user skipped or asked for a default.
- **Unknown**: The field affects execution and cannot be inferred safely.

## Question Sequence

Ask these in order, skipping any field already confirmed or confidently inferred.

### 1. Workflow Goal

Purpose: Lock the workflow target before collecting implementation details.

Recommended structured question:

```markdown
What do you want this workflow automation to produce?
```

Options:

- **Automation-ready SOP (Recommended)**: Best when the user wants a reusable process first.
- **Codex recurring automation**: Best when the user wants Codex to run it on a schedule.
- **Both SOP and automation handoff**: Best when the process should be documented and then connected to Codex.

Autofill:

- If the user names a business domain, generate a draft workflow name.
- If the user says "daily", "weekly", or similar, set trigger/frequency.

### 2. Source Materials

Purpose: Let the user provide websites, local paths, screenshots, templates, or examples.

Recommended structured question:

```markdown
What source material should I use to understand the workflow?
```

Options:

- **Websites or platform pages (Recommended)**: Use when the workflow depends on browser/platform operations.
- **Local files or folders**: Use when the workflow depends on exports, templates, repos, spreadsheets, or generated assets.
- **I will describe it manually**: Use when no source material is ready.

Autofill:

- If a URL is provided, add it to Source materials and inspect it when tools/permissions allow.
- If a local path is provided, add it to Local paths/workspace and inspect it when accessible.
- If a source is blocked, mark the access limit and ask for pasted content or screenshots.

### 3. Current Workflow

Purpose: Capture how the work is done today.

Recommended structured question:

```markdown
How should I capture the current workflow?
```

Options:

- **Step-by-step notes (Recommended)**: Best for reliable SOP conversion.
- **Rough description**: Best when the workflow is still informal.
- **Infer from sources**: Best when files, screenshots, or websites already show the process.

Autofill:

- Convert rough notes into a numbered current workflow.
- Mark inferred steps as assumptions.

### 4. Automation Boundary

Purpose: Decide what Codex may do autonomously.

Recommended structured question:

```markdown
How autonomous should Codex be?
```

Options:

- **Draft and report only (Recommended)**: Codex prepares outputs and asks before publishing or external side effects.
- **Run low-risk steps automatically**: Codex automates reversible, local, verifiable steps.
- **Maximum automation with approval gates**: Codex runs most steps but pauses before sensitive actions.

Autofill:

- Default live publishing, payments, customer communication, supplier contact, marketplace listing, and production changes to approval-gated.
- Default local drafting, summarizing, classification, file generation, and report writing to automatable when inputs are clear.

### 5. Codex Automation Target

Purpose: Choose whether the SOP should become a Codex automation.

Recommended structured question:

```markdown
Should this be connected to Codex automation?
```

Options:

- **Detached workspace job (Recommended)**: Best for recurring work that reads/writes local files or reports.
- **Thread follow-up**: Best for reminders, check-ins, and continuing this conversation later.
- **Not yet**: Generate the SOP and reusable prompt only.

Autofill:

- If local files, templates, exports, or generated reports are required, recommend detached workspace job.
- If the user wants a short reminder or follow-up under one hour, recommend thread follow-up.

### 6. Schedule and Workspace

Purpose: Collect the minimum fields required for Codex automation.

Recommended structured question:

```markdown
What schedule and workspace should Codex use?
```

Options:

- **Use a local workspace path (Recommended)**: Best for file-based recurring jobs.
- **Use this current thread only**: Best for follow-ups and reminders.
- **Decide later**: Keep the automation handoff as a draft.

Autofill:

- If a path was already provided, use it as the workspace.
- If no schedule is provided, mark schedule as unknown rather than inventing one.
- Do not create a running automation unless the user explicitly asks or confirms.

### 7. Verification

Purpose: Ensure the workflow can prove completion.

Recommended structured question:

```markdown
How should Codex prove the workflow is complete?
```

Options:

- **Generate a completion report (Recommended)**: Best default for Codex automations.
- **Create files plus report**: Best when the workflow produces drafts, exports, or artifacts.
- **Ask for human review**: Best when quality or platform policy judgment is required.

Autofill:

- For Codex automations, always include a completion report.
- For marketplace, ecommerce, publishing, or customer-facing workflows, include human review before external publication.

## Progress Response Format

After each question is answered, respond briefly:

```markdown
Captured:
- [confirmed field]

Autofilled:
- [inferred/defaulted field]

Still needed:
- [next material decision]
```

Then ask the next one-question Plan Mode prompt.

## Finalization

Before writing the SOP, show a compact confirmation summary:

```markdown
Ready to generate:
- Workflow:
- Goal:
- Sources:
- Automation boundary:
- Codex automation target:
- Workspace/schedule:
- Verification:

Assumptions:
- [assumption]
```

If any high-risk field is unknown, ask one final question. Otherwise generate the SOP and, when requested, the Codex Automation Handoff.
