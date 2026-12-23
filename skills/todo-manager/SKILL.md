---
name: todo-manager
description: Creates and maintains GitHub Issues and repository Projects as the default task tracker, or a separately requested Markdown workbench. Use when tracking work, preparing handoffs, managing todos, or when the user asks to create a project, issue, feature, or work record in the established task source.
metadata:
  version: "3.0.0"
  category: workflow
---

# Todo Manager

Use GitHub Issues and one GitHub Project per repository for new task tracking
when no other tracker is established. Keep Markdown as a separate, available
backend, not a mirror of GitHub: the existing
[workbench reference](references/workbench.md) remains the authority for that
workflow. Follow the [GitHub workflow and schema v1](references/github.md) for
GitHub operations and optional Markdown import.

## Choose the source before writing

1. Respect the user's requested scope and declared tracker, including external
   systems. If the request conflicts with another clearly active queue or
   tracker, clarify before writing. Otherwise check actual active use rather
   than treating a remote, enabled Issues tab, or old TODO file as proof.
2. Continue a clearly active Markdown queue without assuming it should migrate.
   If two queues appear live, ask which one owns the work. For a new task with
   no established authority, default to that repository's GitHub Issues and
   Project. Do not create a second live queue.
3. For GitHub, identify the repository and its own Project. Agents and apps
   aggregate across repositories through the GitHub API, not a shared Project.
   For a Markdown request or continuing queue, read
   [references/workbench.md](references/workbench.md). Do not migrate merely
   because GitHub is present.
4. Check destination, visibility, access, and write authority before publishing.
   Read-only requests and exploration stay read-only. Ask before Project/field
   setup, backlog migration, destructive operations, changing another person's
   assignment, or requesting additional access. Missing access is a reported
   gap, not an empty backlog or permission to make a local substitute.
5. Read applicable agent instructions and inspect the selected queue or issue
   before recommending work or creating a task. Search for duplicates, check
   ownership and relationships, and report incomplete access. Recommend the
   next task; do not start it by inference.

## GitHub tracking

Follow [GitHub Issues and Projects](references/github.md) for schema v1,
repository-scoped reads, issue creation/update, relationships, Project fields,
review gates, closure, and optional import. Use one authoritative value per
concept. Do not invent general `gh issue` custom-field flags: resolve required
Project field names/options per repository and use the supported Project
commands. Check `gh` command help, permissions, visibility, existing automation,
and current values before writing. Never configure fields or account-wide issue
types without approval.

Use one issue per meaningful outcome and one checklist in its body. Use
sub-issues for independently deliverable or assignable outcomes; containment
does not imply dependency. Keep task-specific research, validation notes,
progress, and concise handoffs in the issue/comments. Put maintained
specifications and evidence useful beyond the task in Git. Link an issue and
repository ADR both ways for consequential, hard-to-reverse decisions.

Project readiness asks whether an agent has enough direction to start; it does
not replace blocker relationships. Priority is separate from work status.
Issue open/closed state is separate from work status; closed is not proof of
completion. `complete` requires the full agreed outcome and required checks to
be delivered and verified. Do not let automatic closure, merge, or board moves
substitute for verification.

## Separate Markdown backend

Use this only when the user requests Markdown or a clearly active Markdown
queue remains authoritative. Read [Markdown task management](references/markdown.md)
for discovery, numbering, coordination and checkpoints. Follow the templates and
closeout rules in [references/workbench.md](references/workbench.md); preserve
existing records and their formats until migration is authorized. For new or
explicitly migrated work records, use frontmatter for status, optional PR,
blockers, parent/child relationships, and tags.
Respect existing metadata and plaintext records.
Tags are an optional nonempty list, not a required taxonomy. Substantial or
multi-session work still defaults to a durable work README in this backend. Before creation, search the index. Reuse a matching
record. Preserve existing standalone notes and unknown non-sensitive metadata
until migration is authorized. Ask for the user's decision before
creating when authority or scope is materially ambiguous. A settled contract is
not a prerequisite: a purpose and current scope can be stated honestly before
its behavior contract is settled; exploratory conversation alone does not
authorize task writes.

The Markdown backend retains its pre-merge completion convention. At authorized
closeout, `status: complete` records verified local scope,
not that a PR merged or a release occurred. Set it only when the whole scope
and required checks pass. Failed delivery is reported separately.
No ceremonial post-merge status commit is needed. This reference owns Markdown
lifecycle rules; `repo-commit` applies local review and commit closeout, while
`ship` checks remote delivery requirements. These Markdown rules do not redefine
GitHub's `complete`, which means delivered and verified as specified in the
GitHub reference.

## Optional Markdown import

Import only when the user requests or agrees to it. Follow the preview,
privacy, deduplication, relationship, reconciliation, and cutover guidance in
[references/github.md](references/github.md). Preserve the Markdown source and
its authority until the imported issues and Project values are verified; do not
leave two independently editable live queues. Never translate a legacy
`complete` into verified GitHub delivery without evidence.
