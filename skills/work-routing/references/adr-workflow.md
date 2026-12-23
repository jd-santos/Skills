# ADR discovery, drafting, and supersession

During authorized development, notice consequential, hard-to-reverse choices
that would be surprising without context. A routine implementation choice,
ordinary term, or task-specific decision that belongs only in current work is
not an ADR. Record a specific proposal as `Proposed` only when it is intentionally
put forward for approval; use `Accepted` only after the decision authority agrees.

## Discover before drafting

1. Have `todo-manager` locate the authoritative task record and its current
   discussion. Keep working decisions and unresolved questions there; do not
   replace the task checklist with an ADR.
2. Search the repository's maintained architecture/domain docs, entry-point
   links, existing ADRs, and relevant code/history for an established decision
   path, format, status vocabulary, and prior decision on this subject. Follow
   the project's convention rather than creating a parallel ADR collection or
   moving old records.
3. Check whether an existing decision already covers the tradeoff and whether
   the proposed choice actually replaces it. If the evidence or decision
   authority is unclear, report that uncertainty; do not infer acceptance from
   implementation, a merge, or silence.
4. If the choice qualifies and no convention exists, use
   `docs/adr/NNNN-<decision>.md`. Check existing files and references before
   choosing the next unused number. Create the directory and record only when a
   qualifying decision needs one.

## Draft and link the decision

Use the repository's template if it has one. Otherwise keep the ADR concise:

- A descriptive title and status: `Proposed`, `Accepted`, `Deprecated`, or
  `Superseded` (unless the project uses its own terms).
- The context and actual tradeoff, including material alternatives and why they
  were rejected.
- The decision, its consequences, and unresolved limitations or follow-up.
- A link to the originating task record; link that record back to the ADR.

Keep the durable rationale in the ADR, not a second execution plan. The task
record remains authoritative for status, acceptance criteria, and work steps.
On GitHub, keep the working decision and discussion on the issue and link the
issue and ADR both ways. Keep proposed, accepted, and implemented distinct: `Proposed` is not approval;
`Accepted` means the decision was agreed, not that it has shipped. Add
implementation evidence or PR links only when verified. Do not write an ADR as
accepted while a consequential choice remains unresolved.

## Supersede without erasing history

When a new accepted decision replaces an existing ADR:

1. Draft a new ADR for the replacement choice and its current rationale.
2. In the new ADR, identify the old record with `Supersedes:` and link it.
3. Change the old ADR's status to `Superseded` and add `Superseded by:` with a
   link to the new ADR. Preserve its original reasoning and context; do not
   silently rewrite it to match the new choice or delete it.
4. Repair relevant current-doc and task-record links so readers can find the
   replacement. Label any retained plan or guidance as historical when it is
   no longer current. Keep the task's work and implementation status separate
   from the ADR's decision status.

Use `Deprecated` when a decision is no longer current and there is no direct
replacement. State why and link to current guidance when one exists. If the
replacement relationship is uncertain, do not mark an ADR superseded; state the
uncertainty and resolve it with the decision owner first.

## Quick checks

- A low-risk choice of local variable naming needs no ADR; record only task work
  that needs to travel across the task's lifecycle.
- An agreed, difficult-to-reverse data or architecture tradeoff merits an ADR:
  search existing decisions, capture its rationale, and cross-link it with the
  authoritative task record.
- If a later choice replaces an accepted ADR, preserve the old record and mark
  both directions of supersession; an implementation or PR alone does not make
  the old rationale disappear.
