# Codex Execution Handoff Format

Use this reference when converting a SOP into a one-off Codex execution prompt, a reusable prompt block, or a skill-like workflow package.

## Handoff Principles

- Make the handoff self-contained. A fresh Codex session should not need hidden chat context.
- Name exact source locations, file paths, URLs, accounts, tools, and expected output destinations when known.
- Separate actions Codex may do from actions that require human approval.
- Include verification steps, not just generation steps.
- Report assumptions and blockers instead of silently filling risky gaps.

## One-Off Codex Handoff

Use this when the user wants Codex to run the workflow once.

````markdown
## Codex Execution Handoff

### Goal
[What Codex should accomplish.]

### Inputs
- [Input source and required format.]

### Workspace
- [Absolute local path or "No local workspace required."]

### Allowed Actions
- [Actions Codex may perform without more confirmation.]

### Approval Gates
- [Actions Codex must pause before doing.]

### Steps
1. Load and inspect the inputs.
2. Follow the SOP step by step.
3. Produce drafts or outputs in the requested destination.
4. Verify the acceptance criteria.
5. Report outputs, evidence, assumptions, and blockers.

### Expected Outputs
- [Output file/report/message.]

### Completion Report
- [What Codex should tell the user when done.]
````

## Reusable Prompt Block

Use this inside every SOP unless the user asks for a different format.

```text
Use this SOP to run the workflow: [workflow name].

Goal:
[Goal]

Inputs:
[Inputs and where to find them]

Workspace:
[Absolute path or "not required"]

Allowed actions:
[Actions the agent may perform]

Approval gates:
[Actions requiring confirmation]

Run instructions:
1. Load the required context.
2. Follow the Agent-Ready SOP step by step.
3. Pause and ask before approval-gated, unsafe, external, or irreversible actions.
4. Verify acceptance criteria using observable evidence.
5. Report completed outputs, evidence, assumptions, and unresolved blockers.
```

## Skill-Like Workflow Package

Use this when the user wants to turn the workflow itself into a reusable skill.

```text
[skill-name]/
├── SKILL.md
├── references/
│   ├── workflow-rules.md
│   ├── input-format.md
│   └── examples.md
├── assets/
│   └── output-template.md
├── scripts/
│   └── validate_output.py
└── evals/
    └── evals.json
```

Recommended division:

- `SKILL.md`: trigger description, core workflow, safety rules, output standards.
- `references/`: detailed domain rules, workflow patterns, examples, edge cases.
- `assets/`: templates copied or filled for the user.
- `scripts/`: deterministic validation, conversion, formatting, or packaging.
- `evals/`: realistic prompts and expected outputs for testing.

## Quality Checklist

- [ ] The handoff has a clear goal.
- [ ] Inputs and output destinations are named.
- [ ] Allowed actions are separated from approval-gated actions.
- [ ] The prompt includes verification and reporting.
- [ ] The prompt can run without relying on the original conversation.
- [ ] Human judgment remains explicit where required.
