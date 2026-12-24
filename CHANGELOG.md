# Changelog

Notable changes to the Skills collection, using
[Keep a Changelog](https://keepachangelog.com/) sections. Release dates are used
unless the project adopts a versioning policy.

## Unreleased

### Added

- Add `repo-catch-up` for resuming familiar projects and `repo-summarize` for
  architecture orientation. Each writes a replaceable offline HTML report.
- Add `write-alt-text` for accessible image descriptions that preserve visual
  jokes, references, and the key findings in charts.
- Track Inanna Malick's MIT-licensed `proptest-praxis` skill at a reviewed commit
  for model-based property testing and focused regression fixes.
- Add `dev-coordination` for bounded Pi delegation, named Herdr task tabs and
  panes, and explicit closeout for finished workers. The router selects it
  when asked to delegate or arrange development sessions.
- Add `dev-brief` for cutting source material down to a message-sized ask or
  decision explanation for a developer, and add `shareable-doc-writer` for
  restructuring technical documents without losing detail. Both build on
  `core-writing` and `technical-writing` and are listed under Communication.
- Add `repo-commit` for local repository review and authorized staging/commits,
  separate from remote delivery, plus a targeted developer-workflow migration guide.

- Add `work-contract` for behavior synthesis and proportional decomposition in
  the established task source, without duplicate checklists or a mandatory spec.
- Add `work-routing` for automatic capability selection and optional direct
  invocation, and pin `grilling` at the reviewed MIT-licensed commit.
- Reject symlinked tracked-skill caches before Git cleanup and detect changes to
  installed helper executable bits during verification.
- Add `study-cards` for sourced, Mochi-compatible Markdown flashcards and
  optional direct insertion into Mochi.
- Add a confirmed `tracked-skills add` workflow that validates and pins
  external skill sources, and register Herdr with upstream attribution.
- Add `core-writing` as the shared voice for prose and copyable text, with
  lightweight routing to focused writing skills.
- Add `i-am-baby` as a cross-stack teaching overlay for explaining consequential
  concepts without replacing domain-specific skills.

### Changed

- Default new task tracking to GitHub Issues and one Project per repository.
  Preserve active trackers, make Markdown import opt-in, and distinguish
  verified delivery from issue closure. Link consequential decisions to ADRs.

- Relicense the collection from GPL-3.0 to Apache-2.0 so the skills can be
  reused in work and proprietary projects. External tracked skills keep their
  upstream licenses.
- Rewrite `create-skill`, `create-agents-md`, and `example-skill` around current
  guidance: spec-only frontmatter, no fixed section template, test-driven skill
  iteration, and a short, hand-written AGENTS.md.
- Move `version`, `author`, `category`, and `requires` under `metadata` in every
  skill so they pass the Agent Skills spec, and state `core-writing`
  dependencies in skill bodies where only frontmatter named them.
- Add documentation and visual maintenance guidance to `add-pi-feature`, including
  editable recreations, sanitized screenshots, and public-repository checks.
- Refocus `ship` on explicitly requested pushes and PRs, composing local
  preparation through `repo-commit`. Review-only and local commit requests do not
  authorize delivery.
- Make grilling explicit opt-in with full decision-space exploration. Ordinary
  clarification leaves routine implementation choices to the agent.
- Reorganize the README around the developer workflow and document its companion
  skill set without mandatory stages or a manual adoption review.

- Make the work README the default home for full behavior contracts and design,
  including substantial work; attach subject-named detail only when useful.
- Add lean YAML work-record metadata: `status` and optional `pr`, `blocked_by`,
  `parent`, `child`, and `tags`, with independent hierarchy/dependency semantics. Existing
  records retain their format until migration is authorized. Reviewed pre-merge
  completion no longer needs a post-merge status-only commit.
- Connect the router to the installed grilling source without another interview
  wrapper, and stop mirroring volatile status in the workbench map.
- Give `todo-manager` record creation and lifecycle ownership. Preserve existing
  notes without retaining a competing standalone tracker schema. Records can
  capture authorized work before its behavior contract is settled.
- Make contract readiness depend on resolved consequential behavior and credible
  validation. Execution uses the agreement; material scope, delivery, or
  dependency changes return to the user instead of silently becoming commitments.
- Let `work-routing` consider substantial project-specific answer-only work for
  backlog capture while leaving exploration and read-only requests untouched.
- Number work folders by creation order, backfill the six existing records,
  and keep their IDs stable across priority or status changes.
- Clarify when TODO items need a work record, add stable active and retained
  record navigation, and document required or optional human review during
  closeout.
- Replace `technical-writing-style` with a focused `technical-writing` skill
  that builds on `core-writing`. Commit and changelog writing now use the same
  baseline while remaining operational workflows.
- Replace the default TODO status sections and Done task ledger with a root
  `todo/` workbench: a P1–P5 priority index, human introduction, history links,
  and stable work folders for substantial efforts. The todo-manager setup now
  treats `todo/README.md` as a human-facing project introduction that credits
  the workflow and explains its core concepts. Existing queues require an
  authorized migration rather than silently creating a second tracker.
- Connect planning and shipping to work records, with separate agent ownership,
  partial-delivery handling, reviewed artifact cleanup, and explicit approval
  for file deletions. Commit and PR prose carry important reasoning into Git
  history; changelogs retain their existing location and release-note role.
- Reframe the current work as a planning and execution workflow, rather than an
  upstream integration. Keep external source and license attribution intact.

### Removed

- Retire `project-issue-note`; salvage record discovery, duplicate prevention,
  and preservation guidance into `todo-manager`. Rename `to-spec` to
  `work-contract` without compatibility wrappers or bulk note migration.
- Retire the mandatory `planning-first` skill in favor of optional `work-routing`
  and explicitly invoked, pinned `grilling`.
- Remove the overlapping `swift-mentor` skill and route Swift teaching guidance
  through `i-am-baby`.
