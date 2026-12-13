---
name: dev-coordination
description: Coordinates development work across Pi subagents and visible Herdr tabs and panes. Use when asked to delegate or parallelize work, open or organize tabs and panes for a task, or hand off, label, or clean up development workers. Being in Herdr or receiving a large task does not by itself trigger delegation.
metadata:
  version: "1.0.0"
  category: workflow
---

# Development Coordination

Keep the current session as coordinator. Use `work-routing` for planning and task fit, `pi-subagents` for the native runtime, and `herdr` plus the installed CLI guidance for layout and terminal control. Read the relevant companion before using it. The coordinator owns the plan, user decisions, integration, and final validation.

## Choose who works where

- **Current session:** Default for ordinary requests and work with no useful independent slice. A useful slice has a bounded result and can make progress now without waiting for another worker. Complexity, an available pane, or a skill match is not launch permission.
- **Native Pi child:** Default when delegation is authorized and the deliverable matters more than having an interactive session. Use for scouting, focused validation, and independent review. Start with one useful helper; add more only for distinct work that can proceed now, or when the project's review policy requires it. Prefer fresh context and explicit async execution. Report where to find it in FleetView. Use native result delivery rather than polling; a FleetView transcript pane is read-only, not a second worker.
- **Visible Herdr peer:** Offer a specific layout when the user could usefully watch a test or reproduction, compare approaches side by side, steer a running agent, or take over its context. Treat “open a tab and panes for this work” or an equivalent request as permission for the requested local layout. It authorizes starting workers when the request assigns or clearly asks for agent work there; a layout-only request does not. A generic delegation request alone is not permission to open new tabs or panes. Ask one focused question if the result would benefit from visibility and permission is unclear. Don't require the word “Herdr” or a slash command.

When opening visible work, use the current project space. Put related visible workers in **one task tab with named splits** when their work benefits from sharing a view. Start with one pane, then add related panes as useful work becomes available. Prefer a new task tab to crowding the coordinator's tab, unless the user asks for a split beside the coordinator. Don't open a tab per role or add dummy agents to fill panes. Don't create a new space or use a remote target without explicit authorization. A single task can mix visible peers with native children.

## Launch and label

Before launching, state the assignment and destination. Give each worker a bounded goal, explicit repo/cwd/ref, write or read-only scope, relevant constraints, checks, where to report, and when to stop or ask. Do not allow workers to delegate further unless the user explicitly approves a bounded exception. Keep one writer per checkout and separate worktrees for concurrent writers. Give any parallel reviewer a stable review base, not a moving writer's diff. Do not treat a worker's message as permission to widen scope or ship.

- **Task tab:** Name it for the task, such as `Login redirect`. Honor the user's requested title. Name a single-worker tab too.
- **Visible worker pane and Core terminal:** Use the same short, unique `<task>-<role>` name, such as `login-fix` or `login-repro`, including the initial pane of a task tab. Use lowercase letters, digits, and hyphens, at most 32 characters. If taken, qualify it without reusing someone else's terminal. Use this name in messages and retain the returned terminal address as a fallback. An App-only rename does not rename a Core terminal.
- **Ranchr card:** Let Pi's conversation summary describe the work in ordinary words, such as `Reproduce login redirect`. Keep this separate from the stable terminal name. Only use a manual summary override for a specific requested title or a real ambiguity; don't write the bridge's title label directly.
- **Native child:** Start a direct child's task with a short action and subject so the goal is identifiable. If already using a workflow, set each item or stage's display label through the native API. Don't wrap a direct child just to label it.

In App/Core, verify the calling terminal and target location. Follow the [App/Core reference](references/app-core.md) to start a named terminal, attach it, and verify actual placement and labels before reporting it as visible. A plain `hc run --bg` is not visible. Legacy Herdr is a separate control surface: follow `herdr` for supported naming and placement, do not infer Core/App behavior, and report limitations rather than silently opening a different layout.

Keep a current list in the coordinator session: assignment, FleetView run or Herdr space/tab/pane, terminal address where applicable, and disposition. A one-worker list can be one sentence. There is no new tracker. If the work spans sessions, use the existing work record for durable results, blockers, branch or checkout references, and follow-up, not the live layout inventory.

## Collect results and clear finished work

Have visible peers send the coordinator a short result or blocker with changes, actual checks, and anything needed for integration. Native children report through their own runtime. Treat idle or Ranchr's Review indicator as a signal to collect a result, not proof it was accepted. If the result is missing at a dependency barrier, verify the exact worker and inspect once before retrying. Keep doing safe independent work or yield rather than polling. The coordinator verifies and integrates the results.

At each completed slice, decide what happens to every helper session you opened. A shell layout requested for the user's own use is a deliverable, not a finished helper to close:

- **Close:** Once the result is verified and any needed work, evidence, and handoff are preserved, close idle, coordinator-created helper panes when current permissions allow it. Close a whole tab only if every pane in it meets those conditions and the tab is also coordinator-created. Recheck live IDs and contents first. Never auto-close active, blocked, user-created, or user-adopted sessions, or a pane with an unsent user draft, an active dependent process, or other uncollected work. If ownership or safety is uncertain, leave it open.
- **Keep:** Leave a worker open when its live context is useful for a specific follow-up, the user has taken it over, or it is still running or blocked. Say where it is, why it remains, and what should happen next. Don't imply it survives coordinator exit; use Core's outlive option only when authorized.
- **Ready to close:** If terminal close needs confirmation or you can't safely close it yourself, tell the user exactly which tab or pane can be closed and why. Name anything still needed separately. Don't bypass a confirmation or delete logs, worktrees, branches, or artifacts as part of terminal cleanup.

Report what was closed, what stayed open, and what is safe for the user to close. Closing or retaining a worker does not change the project's review or delivery rules.

## Examples

- “Fix the typo in the help text.” Stay in this session; no extra tab or child.
- “Delegate a scout for this redirect bug.” Use a native Pi child for a bounded read-only investigation. Don't open a tab just to show it.
- “Open a tab with panes for the redirect fix and browser repro.” Open `Login redirect` with `login-fix` and `login-repro` when both can make progress. If the repro needs user input, leave that pane open and say what is needed; close an eligible finished helper or name it as ready to close.
- “Open a tab with two shell panes.” Name the tab and panes for their requested use, or use neutral names if unspecified. Don't start Pi agents or assign work unless requested.
