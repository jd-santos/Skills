---
status: in_progress
---

# Development coordination

## Purpose

Keep everyday development in one Pi session. When delegation or visible layout
is requested, make workers easy to find, steer, and close without another task
tracker or required invocation phrase.

## Decisions and acceptance criteria

- Natural phrases such as “open a tab and panes” select visible coordination;
  the request determines whether to open shells or assign agent work. Work size
  and the presence of Herdr are not launch authorization. Native Pi is the
  default for authorized delegation, but recommend a visible layout when
  watching, comparing, steering, or taking over would help.
- Group related visible workers in a named task tab when useful. Each pane and
  its Core terminal share a stable task-and-role name. Ranchr still shows the
  Pi summary. Keep the existing distinctions between FleetView and visible
  peers.
- Make the coordinator responsible for collecting and verifying results and
  deciding whether each helper can close. Only close eligible sessions it
  created, within existing permission and confirmation rules. Name helpers
  that are ready to close or staying open for a concrete reason.
- Start with skill instructions and existing controls. Add automation only if
  a trial exposes a specific gap that the skill cannot handle.

## Work

- [x] Inspect the current Dotfiles guidance, Herdr command surface, and Pi configuration.
- [x] Implement the coordination skill, route it from `work-routing`, and align the Pi guidance.
- [x] Walk representative prompts through the instructions and resolve review findings.
- [ ] Try one real development task in Herdr App and check that its grouping, names, and close-or-keep report are useful.

## Validation approach

Check an ordinary fix, native delegation, a visible paired fix and repro, and a
layout-only request. Verify that permissions and a user-adopted pane prevent
automatic close. Distinguish repository and command-schema checks from a live
Herdr trial.

## Validation so far

A source walkthrough checked four examples. A typo fix stays in the current
session; a delegated scout uses FleetView; a paired fix and repro share one
named tab with separate worker panes; a shell-only request creates no agents
and leaves the layout for the user. Blocked, adopted, or draft-bearing panes
are excluded from automatic closeout. Where a safe close needs confirmation,
the coordinator identifies the pane instead of bypassing the safeguard. This
walkthrough did not test fresh-agent routing or operate the live App.

All 44 Python instruction and tooling tests passed. The local link check found
no broken paths or anchors in 74 references across the affected skill, router,
docs, and task index. Installed Core 0.1.23 and App 0.1.21 help confirmed the
launch, attach, rename, and close command surfaces.

The correctness reviewer found no issues. The design reviewer noted that Pi's
fallback naming rule also read as applying to shell-only panes, and that the
App/Core procedure appeared in two places. The fallback now names worker panes
explicitly, and the Pi reference links to the skill's procedure. Both reviewers
read the current Pi guidance but could not inspect the parent repo diff
independently; the coordinator checked the diff and command help directly.
