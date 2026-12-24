---
status: complete
---

# Route work through GitHub Issues and Projects

Make GitHub the default for new task tracking. Keep the Markdown workbench available by request. Preserve shared metadata but distinguish [GitHub delivery and verification](../../../skills/todo-manager/references/github.md) from [Markdown pre-merge completion](../../../skills/todo-manager/references/workbench.md). Existing queues stay in place. No live Project setup or migration is authorized.

## Agreed routing and authority

Use one GitHub Project per repository. Agents and apps aggregate across repositories through the GitHub API, not a shared Project. Keep field meanings consistent and resolve field IDs in each repository's Project.

During authorized development, agents may create and update relevant issues and maintain their existing Project fields without asking for each edit. Check the destination and visibility before publishing. Ask before configuring Projects or fields, migrating a backlog, performing destructive operations or changing someone else's assignment. Read-only requests and exploration stay read-only.

Respect the requested scope and declared tracker, including external systems. If they conflict, clarify before writing. Otherwise look for active use, not just a GitHub remote, enabled Issues tab, or old TODO file. Continue a clearly active Markdown queue without assuming it should migrate. Ask if two queues appear live. For an unconfigured GitHub repo, prefer Issues and its own Project. Missing access is not an empty backlog or permission to create local files.

When asked what to work on, query the relevant Project view scoped to the repository. Check priority, blockers, ownership and review gates before recommending work. For a specific issue, fetch it directly, then read relevant relationships, current discussion, PRs and ADRs. Search before creating. Report incomplete access. Recheck for concurrent edits before updating; never overwrite a collaborator's changes or claim work by inference.

## Agreed GitHub schema

Require priority, work status, type (Feature, Bug, Task, Research, Decision) and readiness (Needs clarification, Ready). Readiness describes whether an agent has enough direction to start, not whether dependencies are clear. Keep context size separate from optional effort (XS through XL). Assignees, labels and milestone are optional. Allow repository-specific extensions without imposing dates or sprints.

Recommend rather than start the next task. Weigh urgency, readiness, blockers, what the work unlocks, concurrent ownership and session capacity. Use one issue per meaningful outcome, checkboxes for steps and sub-issues for independently deliverable or assignable outcomes. Suggest unrelated discoveries before filing them. Record a branch or PR when available and leave concise handoffs, not agent telemetry.

Use one authoritative value per field. Inspect existing options, permissions, visibility and automation before proposing configuration. Prefer compatible issue fields shared across views; otherwise use a designated Project's fields. Never redefine account-wide options silently.

| Current concept | GitHub home |
| --- | --- |
| Priority | Priority: P1 Rush, P2 High, P3 Essential, P4 Low, P5 Minor. Preserve assigned values; flag provisional P4. |
| `status` | Work status: `planned`, `in_progress`, `blocked`, `awaiting_human_review`, `ready_for_review`, `ready_for_merge`, `complete`. Separate from issue closure and delivery. |
| `pr` | Verified PR references. Use non-closing references for partial work. |
| `blocked_by` | Native issue dependencies. Link external or PR prerequisites in the body. State unresolved human decisions explicitly. |
| `parent`, `child` | Parent and sub-issues for independent ownership or delivery. Containment does not imply dependency. |
| `tags` | Existing subject labels where equivalent. Preserve unmapped values for review. |
| Context estimate | Small, medium or large on the relevant packet, not an effort estimate. |
| Inline task or work README | Issue body with one checklist. Add contract, acceptance criteria, review timing and instructions, validation, handoff and evidence links as needed. |
| History | Closed issues, Git, PRs and releases. No second Done ledger. |

Use assignees for agreed ownership and PR reviewers for code review. Neither proves human signoff. Required reviews block only their stated boundary. Check entire scope and required child outcomes before completion. Do not let automatic closure, merge or board moves substitute for verification. Report failed delivery separately.

Follow the [existing ADR guidance](../../../skills/work-routing/references/adr-workflow.md): keep working decisions on the issue. For consequential, hard-to-reverse tradeoffs, link the issue and repository ADR both ways. Use the existing convention or `docs/adr/NNNN-<decision>.md`. Distinguish proposal, acceptance and implementation. Keep the rationale in the ADR, not a second task plan.

Keep task-specific research, validation notes and progress in issues and comments. Keep specs, maintained documentation and evidence useful beyond the task in Git. Proactively identify consequential decisions and draft an ADR once agreed during authorized development. Use Proposed, Accepted, Deprecated and Superseded unless the repository has its own convention. Preserve superseded decisions.

## Completion and closure

Use Work status for verified progress and the issue's open/closed state for closure. An issue can be `complete` and open. Keep it visible in a pending-closure view. A closed issue is not proof of completion. Check automation before changing fields or using closing keywords.

For GitHub, `complete` means delivered and verified, not locally finished. Preserve the Markdown backend's pre-merge convention. Never translate a legacy `complete` into verified delivery without evidence.

Assess the entire issue, not the latest PR. Stay `in_progress` while implementation remains. Use `ready_for_review` when the full implementation awaits review and `ready_for_merge` when only approved integration remains. A partial merge can leave either state unchanged. Use `blocked` for unmet dependencies and `awaiting_human_review` for required human checks. Keep issues open through required post-merge validation. Allow automatic closure only when the final merge itself satisfies all remaining gates. Otherwise verify delivery and checks before closing. Non-code outcomes can complete and close on verified acceptance. Closure as not planned is not completion.

## Optional Markdown import

Teach the GitHub workflow to interpret readable Markdown, including the custom workbench and ordinary checklists. Do not require a separate conversion skill, a fixed directory layout or a schema upgrade. Only import when the user requests or agrees to it. Preview source-to-issue matches and flag ambiguous priorities, relationships, private material and unmapped metadata. Reuse existing issues on retries. Verify the result before switching authority. Do not delete the source or maintain two live queues.

## Pilot questions

Which repository and visibility should a live pilot use? If its Project is absent, use accessible Issues with the schema v1 body fallback and ask before setup. If access is uncertain, report the gap rather than inferring that a Project is absent.

## Work and checks

- [x] Agree on repository scope, routing, write authority, optional migration and separate completion and closure.
- [x] Focused change [context: small]: test new, Markdown-only, external, mixed, inaccessible and explicitly selected sources.
- [x] Subsystem [context: medium]: adapt `work-routing`, `todo-manager`, `work-contract` and host instructions. Trial issue lookup, Project selection, handoff and ADR discovery without duplicate tracking.
- [x] Subsystem [context: medium]: check catch-up, commit and shipping workflows against partial PRs, review gates, concurrent edits and failed delivery. Verify local commits do not imply remote writes.
- [x] Focused change [context: small]: dry-run a representative migration. Check nested steps, checked state, metadata, links, evidence, privacy and rerun deduplication. Require separate approval for publication and cutover. Keep the original authoritative until reconciliation.

## Offline validation

46 Skills tests and four Pi context-planner tests passed. Two review rounds covered routing, delivery and import guidance. The migration rehearsal preserved nested checks, excluded private notes and withheld unverified delivery. On an interrupted create, match the opaque marker even after a rename; stop if identity is uncertain. The design review prompted explicit routing for proposed ADRs.

The checks cover instructions and tabletop examples, not a live GitHub integration. Project permissions, actual field options and automation require a separately authorized pilot.
