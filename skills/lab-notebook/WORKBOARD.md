# Independent sessions in one study

The notebook records the science. `WORK.kanban.md`, beside `NOTEBOOK.md`, tells sessions in the **same checkout** what work they can pick up and what peers are doing now. The board stays at the study root through promotion. It is local, Git-ignored, and not a backup. Loading, grilling, review and ordinary setup do not create it.

## Initialize from history

On explicit initialization or backfill, or when the first approved handoff/start/resume creates the board, seed it from the **current notebook Map** before processing the requested work. Use the shared-write and ignore rules below. Follow each stable probe ID to its current record, including cycle locations. Use the recorded title, ID, state, revision and relative record link. Include a documented next step if one exists; don't invent a task, owner, or origin session. The JSON provenance is the **card importer's**, not the scientist's.

- `open` → `Deferred`, marked **historical; current ownership not verified**. It is not a released claim. Confirm ownership before resuming.
- `evidence`, `promoted`, `dropped` → `Done`, retaining the exact state and labeling it **historical**. This marks past work, not a new successful result.

Match existing cards by their **own** probe ID or record, not a parent ID in a handoff title or `Builds on` link. Insert only missing cards. Preserve existing cards byte-for-byte, including live progress and unnumbered handoffs. If nothing is missing, leave the file untouched. Report ambiguous matches, duplicate IDs and missing records rather than guessing. Initialization allocates no IDs, starts no probes and edits no scientific records. Lost live notes, owners and unpublished or unclaimed handoffs cannot be recovered from the notebook.

## Publish one handoff

One conversation can grill one question without knowing that a sibling exists. On approval to hand off, publish one `Todo` card titled `<parent ID> / <topic>` (topic alone without a parent). Include enough for a fresh session: question, parent record and revision or input version, assumptions and undecided points, permitted paths, deliverable and acceptance evidence. An idea for later remains a notebook Idea; a ready card is an agreed executable brief, not permission to start it. A handoff alone creates no numbered probe. If the user asked to run now, publish and claim together.

Use the Markdown Kanban format: `# <study> work`, columns `## Todo`, `## In Progress`, `## Deferred`, `## Done`, each card one `###` block. Use `markdown-kanban` when available for format details; no repo-wide board initialization. Keep ownership and the note in the card's four-space-indented `md` fence, below its one-line JSON provenance (`harness`, `conversation_id`; add `updated_by` when another session edits). Use the actual session identifier or a unique session handle; distinguish originating session from current owner. Tags are for filtering, not locks or lineage.

Read siblings at publication. Distinct scopes can share a parent. If a brief duplicates or conflicts with another, preserve the new assumptions and provenance on a deferred card or in the matching card by agreement; identify the overlap and ask only about the conflict. Do not cancel or rewrite a peer's scope.

## Claim and resume

Start only the work the user selected (including an explicit request to take the next ready card). Resolve “where we left off” using conversation, cards and notebook; ask if ambiguous. Under the shared-write rule below, claim the matching card, record owner and move it to `In Progress`. For a **new** probe allocate the next unused study ID, create the starting README and notebook Map/Log entries, and link the card to that record as one critical section. `Builds on` names actual parents, never the preceding allocated number by default. For **existing** work use its current notebook href and ID; create a card if absent. Check incomplete claims against files before retrying. An active claim by another session permits inspection only. A silent owner, old timestamp or closed chat is not a release: get explicit takeover authorization and establish the old writer has stopped, or wait for release. Claim a released handoff without inventing a new ID.

## Work in parallel

Each owner writes its probe files independently. On claim, meaningful progress, blocker, pause, resume and finish, read sibling cards and replace your card's **one current note**: timestamp, now, next, blocker or consequence for a peer, and evidence link when available. Put it on the board while implementing, not just at the end. A board update is visible, not a notification: if a peer must stop, also contact it through an available channel or tell the user. For a pause, distinguish waiting with ownership retained from a released handoff. `Done` means the agreed task and handback were verified; it changes no scientific state. Record findings, decisions and pending jobs in their normal durable homes.

## Shared writes and checkpoints

Use one short **exclusive lock on the stable study directory** for every board read-modify-write, ID allocation and shared notebook/dashboard publication. On a filesystem with advisory `flock`, use `flock -x -w 15 "$study" <command> ...` (the command performs the entire fresh read, checks, targeted update and readback), or hold the same directory descriptor lock across those operations. All writers must use the same lock target; locking only the write after an unlocked read can overwrite a sibling. Never replace the directory. Use atomic replacement for rewritten files. If locking isn't supported or times out, report the blocked shared update; don't write unlocked. Locks cover bookkeeping, never the probe run, a user decision, or a background job. On partial failure reconcile from live records under lock, rather than allocating again.

Before first creation, verify the board path is untracked and ignored. If no ignore rule applies, add the study-relative exact path (root-anchored) to Git's local `info/exclude`; serialize this append on the common Git directory and recheck. Leave a tracked board or incompatible existing content untouched and ask. Keep this live file out of Git. Apply the existing **Commits and tags** policy unchanged to verified science milestones. Scope any shared-file hunks to this probe; a lock grants no ownership of already-dirty content. If a shared hunk or generated dashboard cannot be isolated, leave it pending with its reason. A board note alone is not a checkpoint.
