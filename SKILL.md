---
name: workflow-sop-builder
description: Transform existing human workflows into automation-ready Markdown SOPs and Codex automation handoffs for Codex, Claude Code, or similar coding agents. Use when the user asks to refactor, standardize, document, automate, decompose, diagnose, or rebuild a current workflow/process into a repeatable SOP; when they want an interactive step-by-step workflow interview or Plan Mode wizard with selectable questions and autofilled defaults; when they provide websites, local file paths, directories, screenshots, examples, or pasted materials as workflow evidence; when they want to turn a workflow into a Codex recurring automation or thread follow-up; or when they need a promptable agent workflow with inputs, outputs, decision points, checkpoints, acceptance criteria, and failure handling.
---

# 重塑工作流

## Overview

Use this skill to turn a user's current workflow into a clear, executable Markdown SOP for Codex, Claude Code, or another agentic coding assistant. When the user wants automation inside Codex, also produce a Codex automation handoff that can be reviewed and turned into a recurring run or thread follow-up.

This skill supports two modes:

- **Paste-and-refactor mode**: The user provides an existing workflow description and wants a SOP.
- **Interactive builder mode**: The user wants to be guided step by step, including uploading or pointing to websites, local files, folders, screenshots, templates, or examples that define the workflow.
- **Plan Mode wizard mode**: The user wants one structured question at a time, with recommended options, free-form fill support, and automatic field inference from prior answers and source materials.
- **Codex automation mode**: The user wants the SOP connected to Codex automation, scheduled runs, monitors, reminders, or proactive follow-ups.

## Core Workflow

1. **Intake**: Ask the user to paste or describe the current workflow if they have not already done so. If they want guided creation, use `references/interactive-builder.md`; if they mention Plan Mode, selectable questions, or autofill, use `references/plan-mode-wizard.md`. Use `references/intake-fields.md` to identify missing critical fields.
2. **Clarify**: Ask only targeted follow-up questions needed to produce a safe SOP. Prefer one compact question list over a long interview.
3. **Gather evidence**: If the user provides URLs, local paths, files, folders, screenshots, examples, or templates, inspect what is accessible and summarize what was learned. Ask for pasted content or screenshots when a source is inaccessible.
4. **Decompose**: Break the current workflow into trigger, inputs, actions, decisions, handoffs, outputs, checks, and failure modes.
5. **Analyze**: Use `references/method-library.md` to choose the right method lens, then use `references/analysis-rubric.md` to identify bottlenecks, ambiguity, risk, waste, automation opportunities, and places where a human decision must remain explicit.
6. **Redesign**: Convert the workflow into an agent-ready sequence with clear step ownership, required context, tool expectations, stop conditions, and verification gates.
7. **Generate**: Produce a Markdown SOP using `references/sop-template.md`. If Codex automation is desired, include a handoff using `references/codex-automation.md`. Do not output YAML or JSON unless the user explicitly asks.
8. **Validate**: Check that the SOP is runnable by a fresh Codex/Claude Code session without hidden knowledge and that any automation handoff has a clear schedule, workspace, prompt, reporting expectation, and safety boundary. If it is not, add assumptions or targeted questions instead of pretending certainty.

## Interactive Builder Mode

When the user asks for a guided or interactive interface, run a conversational wizard instead of asking for the full workflow at once. Ask one stage at a time, summarize after each stage, and allow the user to answer with "skip", "unknown", or "assume a default".

If the user asks for Plan Mode, selectable questions, or autonomous field filling, follow `references/plan-mode-wizard.md`: ask one structured choice question at a time when the host supports it, recommend a default, and maintain a running Workflow Profile.

Use this stage order:

1. Workflow goal and final deliverable
2. Source materials: websites, local paths, files, folders, screenshots, templates, examples, or pasted notes
3. Current human workflow, even if rough
4. Automation target: what the agent should do, assist, ask approval for, or never automate
5. Tools, accounts, platforms, environments, and permission boundaries
6. Codex automation target: one-time SOP, recurring scheduled run, monitor, reminder, or thread follow-up
7. Output format, acceptance criteria, and verification method

When receiving a URL or local path, do not treat it as enough by itself. Inspect accessible content, summarize the relevant facts, and ask the user to confirm or correct the interpretation before using it as SOP truth.

## Follow-Up Question Rules

Ask follow-up questions only when a missing answer materially affects execution safety or SOP correctness. Prioritize gaps in:

- Goal and success criteria
- Trigger and scope boundaries
- Required inputs and source locations
- Expected outputs and destination
- Tools, systems, credentials, or environment constraints
- Source materials such as websites, local paths, files, folders, screenshots, examples, or templates
- Decision points and escalation rules
- Human owners, reviewers, or approval gates
- Acceptance criteria and verification method
- Known failure modes, risks, and rollback expectations

If the workflow is vague, ask concise questions before writing the SOP. If the workflow is complete enough, proceed and list assumptions in the SOP.

## Output Standards

Always produce a Markdown SOP that includes:

- Workflow name, goal, trigger, scope, and assumptions
- Source materials reviewed, required inputs, expected outputs, tools/systems, and constraints
- Method basis, naming only the workflow methods actually used
- Current workflow decomposition
- Problems, bottlenecks, ambiguity, and automation opportunities
- Rebuilt agent-ready SOP with ordered steps, decision points, checkpoints, and failure handling
- Acceptance criteria and verification checklist
- Reusable Codex/Claude Code prompt block for running the SOP
- Codex automation handoff when the user wants recurring or proactive automation

Keep the SOP operational. Avoid broad process-consulting language unless it directly changes what an agent should do.

## Resource Guide

- Read `references/intake-fields.md` when deciding what to ask the user.
- Read `references/interactive-builder.md` when the user wants a step-by-step guided interface or provides URLs/local paths.
- Read `references/plan-mode-wizard.md` when the user wants Plan Mode, selectable questions, guided cards, autonomous choice, or autofilled workflow fields.
- Read `references/codex-automation.md` when the user wants the SOP connected to Codex automation, scheduled runs, reminders, monitors, or thread follow-ups.
- Read `references/method-library.md` when selecting authoritative workflow methods to strengthen the analysis.
- Read `references/analysis-rubric.md` when decomposing or diagnosing a workflow.
- Read `references/sop-template.md` before producing the final SOP.

For small requests, use the references as a checklist rather than copying every heading. For high-stakes, multi-person, or production workflows, be stricter about missing inputs, verification gates, and failure handling.
