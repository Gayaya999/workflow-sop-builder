# Markdown SOP Template

Use this template for the final output. Keep headings that are relevant; do not pad empty sections.

````markdown
# [Workflow Name] SOP

## Goal
[State the outcome this workflow must achieve.]

## Trigger
[State when the workflow starts.]

## Scope
[State what is included and excluded.]

## Assumptions
- [Assumption or "None."]

## Required Inputs
- [Input, source, required format/location, and owner if known.]

## Source Materials Reviewed
- [Website, local path, file, folder, screenshot, pasted note, template, or example.]
- [What was learned from this source.]
- [Access limitation or "None."]

## Expected Outputs
- [Output, destination, format, and completion signal.]

## Tools and Systems
- [Tool/system and how it is used.]

## Constraints
- [Permission, compliance, time, environment, style, platform, or approval limits.]

## Method Basis
- [Method used, e.g. SIPOC, DMAIC, PDCA, BPMN-style modeling, VSM, Kanban, RACI, ISO management-system thinking.]
- [Why this method fits this workflow.]

## Current Workflow Decomposition
1. [Current step.]
2. [Current step.]
3. [Current step.]

## Diagnosis

### Problems and Bottlenecks
- [Issue and why it matters.]

### Ambiguity
- [Unclear instruction, missing criterion, or hidden dependency.]

### Automation Opportunities
- [Step and whether it should be automated, assisted, or approval-gated.]

## Agent-Ready SOP

### Step 1: [Name]
- **Action**: [What the agent does.]
- **Inputs**: [Inputs used in this step.]
- **Output**: [Expected result.]
- **Checkpoint**: [How to verify this step.]
- **If blocked**: [What to ask, retry, skip, or escalate.]

### Step 2: [Name]
- **Action**: [What the agent does.]
- **Inputs**: [Inputs used in this step.]
- **Output**: [Expected result.]
- **Checkpoint**: [How to verify this step.]
- **If blocked**: [What to ask, retry, skip, or escalate.]

## Decision Points
- **If [condition]**: [Action.]
- **If [condition]**: [Action.]

## Failure Handling
- **Missing input**: [Response.]
- **Tool/system unavailable**: [Response.]
- **Conflicting instructions**: [Response.]
- **Unsafe or irreversible action**: [Response.]

## Acceptance Criteria
- [Observable criterion.]
- [Observable criterion.]

## Verification Checklist
- [ ] [Check.]
- [ ] [Check.]
- [ ] [Check.]

## Reusable Codex/Claude Code Prompt

```text
Use this SOP to run the workflow: [workflow name].

Goal:
[Goal]

Inputs:
[Inputs and where to find them]

Constraints:
[Constraints and approval gates]

Run instructions:
1. Load the required context.
2. Follow the Agent-Ready SOP step by step.
3. Pause and ask before any approval-gated, unsafe, or irreversible action.
4. Verify the acceptance criteria.
5. Report completed outputs, evidence, assumptions, and any unresolved blockers.
```

## Codex Automation Handoff

Use this section only when the user wants the SOP connected to Codex automation.

- **Automation intent**: [Recurring run, monitor, reminder, or thread follow-up.]
- **Recommended Codex automation type**: [Thread follow-up or detached workspace job.]
- **Schedule/trigger**: [Human-readable schedule, event, or condition. Do not use raw scheduler syntax.]
- **Workspace**: [Absolute local path(s) Codex should use, or "Not required."]
- **Execution environment**: [Local workspace, worktree, or current thread.]
- **Self-contained automation prompt**:

```text
[Prompt that includes the task, inputs, constraints, output expectations, safety gates, and reporting requirements. Do not rely on prior chat context.]
```

- **Required setup before creation**:
  - [Dependencies, accounts, files, permissions, browser/session access, environment variables, or "None."]
- **Approval gates**:
  - [Actions Codex must ask before doing.]
- **Completion report**:
  - [What Codex should report after each run.]
````

## Completion Standard

The final SOP should be concrete enough that another agent can run it in a new session. If that is not possible from the available information, ask targeted follow-up questions or clearly label assumptions.
