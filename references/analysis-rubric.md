# Workflow Analysis Rubric

Use this rubric to convert an informal workflow into a reliable agent-ready SOP. Pair it with `method-library.md` so the analysis uses established workflow concepts instead of generic advice.

## Decomposition

Break the current process into:

- **Trigger**: What starts the workflow.
- **Context load**: What the agent or human must read, inspect, or receive.
- **Preparation**: Setup, authentication, environment, dependencies, or source collection.
- **Core actions**: The work steps that transform inputs into outputs.
- **Decision points**: Branches, approvals, thresholds, and judgment calls.
- **Checks**: Validation, review, tests, comparisons, or signoff.
- **Delivery**: Where outputs go and how completion is communicated.
- **Recovery**: What to do on failure, missing data, or unsafe uncertainty.

## Method Lens Selection

Choose one to three methods from `method-library.md` based on the workflow:

- Use **SIPOC** when boundaries, inputs, customers, or outputs are unclear.
- Use **BPMN-style modeling** when the workflow has many events, branches, gateways, handoffs, or parallel paths.
- Use **Value Stream Mapping** when lead time, queues, waste, rework, or current-state/future-state comparison matters.
- Use **DMAIC** when improving an existing underperforming process.
- Use **PDCA** when the SOP itself should include iterative improvement after each run.
- Use **Kanban** when work queues, WIP, prioritization, or flow policies matter.
- Use **RACI** when owners, approvals, consultations, or handoffs are ambiguous.
- Use **ISO management-system thinking** when repeatability, auditability, records, and continual improvement are important.

## Bottleneck and Ambiguity Scan

Look for:

- Repeated manual copying, summarizing, renaming, formatting, or status updates.
- Hidden assumptions such as "check the usual place" or "make it look right."
- Missing definitions of done, acceptable quality, or required evidence.
- Unclear ownership, approval, escalation, or communication paths.
- Tool switching that can be reduced or sequenced more safely.
- Steps that require credentials, private data, or irreversible changes.
- Places where the current workflow depends on memory rather than artifacts.

## Automation Readiness

Classify each step:

- **Automate**: Deterministic, tool-accessible, reversible or low-risk, and verifiable.
- **Assist**: Agent can draft, inspect, compare, or prepare, but a human should decide.
- **Human approval required**: External commitment, sensitive judgment, money, production impact, legal/compliance, or irreversible action.
- **Do not automate**: Unsafe, unauthorized, vague, or outside tool access.

## SOP Redesign Rules

- Make the first step load the minimum necessary context.
- Put irreversible or external side effects behind explicit confirmation.
- State exact inputs and outputs before procedural steps.
- Convert ambiguous instructions into observable checks.
- Add checkpoints after setup, before side effects, and before final delivery.
- Include fallback behavior for missing inputs, failed commands, invalid data, and conflicting instructions.
- Keep human decisions explicit; do not hide them inside agent prose.

## Validation Questions

Before finalizing, verify:

- Could a fresh agent run this SOP without the original conversation?
- Are every input, output, tool, and success criterion named?
- Are decision points and stop conditions explicit?
- Is there a verification checklist tied to observable evidence?
- Are assumptions separated from confirmed facts?
- Is the reusable prompt block specific enough to launch the workflow?
