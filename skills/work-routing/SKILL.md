---
name: work-routing
description: Routes software work to the shortest useful process, including task tracking and consequential architecture decisions. Use when the user asks how to approach work, needs ADR discovery, drafting, or supersession, or a task may need domain modeling, a contract, implementation slices, or worker coordination.
metadata:
  version: "1.6.0"
  author: jdwork
  category: workflow
---

# Work Routing

Choose the smallest workflow that fits the user's request. Select useful
capabilities automatically; the user need not name a skill. They may also invoke
any capability directly. This skill is a routing aid, not a required preamble or
a mandatory pipeline, and it does not duplicate the skills it recommends.

`todo-manager` owns task-source discovery, record creation, tracker operations,
and lifecycle. It is GitHub-first for new tracking; do not duplicate its tracker
rules here or in `work-contract`. `work-contract` owns behavior synthesis and
decomposition. The executing agent follows the agreed contract; `repo-commit`
handles local review and authorized commits, while `ship` handles remote delivery
only when requested. Use host discovery or the available sources for
[`todo-manager`](../todo-manager/SKILL.md) and
[`work-contract`](../work-contract/SKILL.md). If a needed capability cannot be
loaded by either method, report the gap rather than substituting silently. File
access alone does not prove catalog discovery or parity across hosts.

## Instructions

### 1. Respect the request

- Follow explicit user direction. If the requested outcome and constraints are clear, do the work directly instead of inserting a planning ritual.
- Keep purely exploratory or unrelated discussion read-only unless the user asks to save it. For a substantial project-specific deliverable, even an answer-only one, check whether it belongs in the established backlog without waiting for the word TODO. An explicit read-only request still forbids task writes.
- Ask about the route only when repository conventions and the request still leave a meaningful choice unresolved. Do not ask the user to discover facts that can be checked safely in the repository or tools.
- For multi-step work, task requests, or a substantial project-fit deliverable that may need backlog capture, load `todo-manager` for GitHub-first source selection, access checks, and record operations. Respect a declared tracker, including external systems; preserve an active non-GitHub queue until migration is authorized and never create a parallel tracker.

### 2. Choose the shortest useful route

| Situation | Route |
| --- | --- |
| Clear, bounded change | Work directly. Skip grilling, a plan file, and optional synthesis skills. |
| Pure exploration or an unrelated question | Answer in chat. Do not create or update files unless asked. |
| Several consequential decisions remain open | Ask ordinary focused questions about unresolved outcomes, scope, or constraints. Leave routine implementation choices to the agent. Do not invoke grilling automatically. |
| The user explicitly requests grilling or its full decision-tree interview | Load the available `grilling` skill and follow its full decision-space exploration and confirmation instructions. Do not narrow it to consequential questions only. |
| Domain terms, relationships, or boundaries are unclear or contested | Compare terms with code and maintained docs and clarify the disputed meaning. An available domain-modeling skill may help; name a missing specialist if requested, but ordinary clarification does not require it or grilling. |
| A substantial behavior contract needs to travel across sessions | Use the available `work-contract` skill only when it adds value; small contracts stay in the established work record. If it is unavailable, name the gap and ask before substituting. |
| Work needs independent implementation slices | Use the decomposition method in `work-contract`: start with one outcome-oriented checklist and real prerequisites. Consequential scope, delivery, or dependency changes require the user's decision; `todo-manager` creates approved records only when useful. |
| The user asks to delegate work or arrange tabs and panes for development | Load [`dev-coordination`](../dev-coordination/SKILL.md) through host discovery or the available source. It owns worker placement, labels, and closeout. Use it for authorized coordination, not for every task with multiple steps. |
| The user asks to create a project, issue, feature, or work record | Use `todo-manager` to find or create the authoritative record in the established task source. Use `work-contract` for missing behavior decisions, not another tracker or note schema. |
| Review repository state or a branch, stage changes, or commit ready work | Use `repo-commit`. Review-only requests stay read-only; stage-only requests do not authorize commits. Local commits do not authorize delivery. |
| Explicitly ship, push, or create/update a PR | Use `ship`, which composes `repo-commit` for necessary local preparation. Respect the requested operation; a push-only request does not authorize a PR. |
| A very large effort still has no clear destination | Mention Wayfinder only as a possible future route if the user wants it. It is not part of the default workflow and must not introduce another tracker. |

Do not recommend every route in sequence. Stop when the current route resolves the need. `grilling`, domain modeling, contract synthesis, and Wayfinder are distinct capabilities, not synonyms for planning.

For a substantial kickoff with a useful independent slice, offer a concrete
coordination option when it would help. A suggestion is not launch permission.
Being in Herdr or having a large task does not authorize spawning workers or
opening layout. Honor explicit tab or pane requests without requiring a special
keyword, and preserve any applicable review policy.

### 3. Use grilling only when invoked

Invoke `grilling` when the user requests it by name or clearly asks for its full
interview, not merely because work is large or decisions are unresolved. Without
that invocation, use ordinary consequential clarification and leave routine
implementation choices to the agent.

Find `grilling` through the host's skill discovery. If it is not listed, check the installed [`../grilling/SKILL.md`](../grilling/SKILL.md) in this collection or the project's configured shared skills directory and read the actual source before using it. If neither source is available, report the gap and ask before installation or substitution. Do not copy its interview into this router. File retrieval verifies only that host/session's access, not automatic discovery or cross-agent parity; a host may need a reload after installation.

When using `grilling`, follow that skill's full decision-tree exploration,
question, and confirmation instructions. Routine implementation choices are
available for exploration too; do not impose a consequential-only filter. The agent owns fact-finding; the user owns unresolved decisions. After the user confirms the shared understanding, continue with the next action they already requested without asking for a second conversational build approval. Normal tool permissions, read-only requests, safety rules, and delivery safeguards still apply.

A suggested route does not authorize file writes, task migration, deletion, installation, commits, or delivery. Do not infer an unanswered decision or permission from silence.

### 4. Keep one source of truth

- Delegate tracker selection, GitHub Issues and Projects, record format, metadata,
  access checks, and lifecycle to `todo-manager`. Follow the user's declared
  source, including external systems. Keep an active existing queue authoritative
  until migration is authorized; do not create a second tracker.
- Put substantial work's scope, behavior contract, acceptance criteria, decisions,
  and one detailed execution checklist in the authoritative task record selected
  by `todo-manager`. Use stable headings for selective reading. Add linked,
  subject-named detail such as research, design, or validation only when it has
  an independently useful reading or evidence purpose, or the user requests it.
  Move detail rather than mirror it; avoid empty scaffolding and progress journals.
- Have `todo-manager` reuse or create a durable record once authorized work needs
  a home and its purpose/current scope are known. It need not wait for a settled
  contract. Exploration and explicit read-only requests do not authorize writes.
  During execution, follow the agreed contract, validate observable outcomes, and
  route needed task-record updates through `todo-manager`. Return material
  conflicts and changed commitments to the user; do not silently rewrite the
  contract to fit the build.
- During authorized development, capture settled working decisions in the task
  record as they emerge. Do not commit each answer or rewrite the whole discussion
  as a transcript.
- Keep tentative terms and scenarios in the authoritative task source. Promote
  vocabulary to existing maintained domain docs only when it is adopted or
  verified beyond the effort. Create a glossary only when several reusable terms
  need one home.
- During authorized development, proactively notice consequential, hard-to-reverse
  tradeoffs that would be surprising without context. When a choice is put
  forward for approval (`Proposed`) or agreed (`Accepted`), follow the
  [ADR discovery, drafting, and supersession workflow](references/adr-workflow.md).
  Keep working decisions in the task record and link the ADR and originating
  record both ways; let `todo-manager` own tracker updates. Do not record every
  implementation choice as an ADR.
- Do not create a new tracker, glossary, ADR, contract document, or ticket tree
  merely because a recommended skill expects one. Follow established project paths.

### 5. Respect capabilities and safeguards

- Check whether a recommended skill is available in the current agent. Name it and the missing capability if it is not. Ask before substituting a manual process.
- Do not assume that skill composition or invocation works the same way in every host. Use only mechanisms verified for the current agent.
- Keep the current parent responsible for any delegation and integration. A skill recommendation does not authorize a child agent to spawn more agents.
- Preserve secret-file protections, read-only modes, ordinary permission prompts, deletion approval, review requirements, and the project's shipping workflow.
- Discovery and documentation skills never create automatic commits or push changes.

## Examples

- A user asks for a small, fully specified typo fix: make the edit directly.
- A user asks for a substantial project-specific comparison without mentioning TODO: answer the question and check whether its agreed follow-up belongs in the established backlog. An explicitly read-only discussion remains read-only.
- A user asks to compare approaches with unresolved product tradeoffs: gather facts and ask focused questions without invoking grilling.
- A user says "grill me on this plan": load grilling and explore its full decision space, then wait for confirmation of shared understanding.
- A user asks to rename a disputed domain concept: check code and maintained terminology, clarify its meaning, and keep useful working notes in the project's task source.
- A user describes a large build with settled behavior but many independent slices: keep one authoritative task record and split its checklist only as much as ownership requires.
