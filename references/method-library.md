# Workflow Method Library

Use this library to make SOP analysis more authoritative. Select only the methods that fit the user's workflow; do not name-drop every method.

## SIPOC

Use for workflow boundary definition and intake.

- **Best fit**: The user has an unclear process boundary, undefined inputs/outputs, missing stakeholders, or vague customers/users.
- **Apply as**: Suppliers, Inputs, Process, Outputs, Customers, plus critical-to-quality requirements.
- **Agent SOP translation**: Turn SIPOC into required inputs, expected outputs, source systems, recipients, and acceptance criteria.
- **Source anchor**: ASQ describes SIPOC as documenting suppliers, inputs/requirements, key process steps, outputs/requirements, customers, and critical-to-quality elements.

## BPMN-Style Modeling

Use for branching, handoffs, parallel paths, and process structure.

- **Best fit**: The workflow has triggers, events, gateways, roles, swimlanes, loops, approvals, or exception paths.
- **Apply as**: Start event, tasks, gateways/decisions, roles/swimlanes, end event, and exception flows.
- **Agent SOP translation**: Make every trigger, decision point, role, and terminal state explicit in ordered Markdown steps.
- **Source anchor**: OMG's BPMN specification provides a notation for specifying business processes in business process diagrams and is also an ISO standard.

## Lean Value Stream Mapping

Use for flow, waste, queues, and current-state/future-state redesign.

- **Best fit**: The user wants to reduce handoffs, waiting, rework, manual copying, batch delay, or cycle time.
- **Apply as**: Current state, future state, information flow, process boxes, lead time, cycle time, uptime/availability, and percent complete/accurate when known.
- **Agent SOP translation**: Show the current workflow decomposition, then redesign for fewer handoffs, clearer information flow, and verifiable quality checks.
- **Source anchor**: Lean Enterprise Institute frames value-stream mapping as diagramming the material and information flows needed to bring a product or service from order to delivery, identifying waste, and drawing current and future states.

## DMAIC

Use for improving an existing process that fails expectations.

- **Best fit**: The user says the workflow is slow, error-prone, inconsistent, costly, or not meeting quality expectations.
- **Apply as**: Define the problem/goal, Measure the current process, Analyze causes, Improve the process, Control the new standard.
- **Agent SOP translation**: Include baseline signals, root-cause hypotheses, revised steps, control checks, and recurring review points.
- **Source anchor**: ASQ defines DMAIC as a structured problem-solving approach for improving existing processes that do not meet performance standards or customer expectations.

## PDCA

Use for continuous improvement and SOP iteration.

- **Best fit**: The workflow should improve over repeated runs or needs a lightweight improvement loop.
- **Apply as**: Plan the change, Do a small-scale run, Check results, Act by standardizing or revising.
- **Agent SOP translation**: Add a post-run review step that records what changed, what worked, what failed, and what to update before the next run.
- **Source anchor**: ASQ describes PDCA as a four-step model for change and continuous improvement that repeats over time.

## Kanban

Use for work queues, flow policies, WIP, and status visibility.

- **Best fit**: The workflow handles many work items, tickets, requests, content pieces, PRs, leads, or tasks moving through stages.
- **Apply as**: Visualize workflow states, define work item types, make policies explicit, limit or inspect WIP, and measure flow.
- **Agent SOP translation**: Add queue states, entry/exit criteria, priority rules, WIP constraints, blocked-item handling, and completion signals.
- **Source anchor**: The Kanban Guide and Kanban University emphasize visual workflow, explicit policies, WIP control, commitment/delivery points, and improving flow.

## RACI

Use for responsibility and approval clarity.

- **Best fit**: Multiple people, teams, reviewers, approvers, or stakeholders are involved.
- **Apply as**: Responsible, Accountable, Consulted, Informed for major steps or deliverables.
- **Agent SOP translation**: Name who performs, approves, advises, and receives updates; put approval-gated steps behind explicit confirmation.
- **Source anchor**: PMI's project-management lexicon defines a RACI matrix as a responsibility assignment matrix using responsible, accountable, consulted, and informed statuses.

## ISO Management-System Thinking

Use for repeatability, auditability, and controlled operation.

- **Best fit**: The workflow needs records, evidence, compliance, standardization, audit readiness, or controlled improvement.
- **Apply as**: Repeatable steps, defined objectives, evidence records, audit/check activities, corrective action, and continual improvement.
- **Agent SOP translation**: Add recordkeeping, verification evidence, versioning, audit trail, and post-run corrective-action loops.
- **Source anchor**: ISO describes management-system standards as specifying repeatable steps for achieving objectives and supporting cycles of self-evaluation, correction, and improvement.

## Selection Rules

- Prefer **SIPOC + BPMN-style modeling** for a first-pass workflow with unclear boundaries and branches.
- Prefer **VSM + Kanban** for queue-heavy delivery workflows.
- Prefer **DMAIC + PDCA** for process improvement requests.
- Prefer **RACI** whenever approval, accountability, or handoff ambiguity appears.
- Prefer **ISO management-system thinking** for regulated, audited, or recurring operational SOPs.
- Keep method references practical: every named method must affect a section of the final SOP.

## Source URLs

- ASQ DMAIC: https://asq.org/quality-resources/dmaic
- ASQ PDCA: https://asq.org/quality-resources/pdca-cycle
- ASQ SIPOC: https://asq.org/quality-resources/articles/sipoc-job-aid
- Lean Enterprise Institute Value Stream Mapping: https://www.lean.org/lexicon-terms/value-stream-mapping/
- OMG BPMN: https://www.omg.org/bpmn/
- Kanban Guide: https://kanbanguides.org/wp-content/uploads/2021/01/Kanban-Guide-2020-12.pdf
- Kanban University Guide: https://kanban.university/kanban-guide/
- PMI Lexicon of Project Management Terms: https://www.pmi.org/-/media/pmi/documents/registered/pdf/pmbok-standards/pmi-lexicon-pm-terms.pdf
- ISO Management System Standards: https://www.iso.org/management-system-standards.html
