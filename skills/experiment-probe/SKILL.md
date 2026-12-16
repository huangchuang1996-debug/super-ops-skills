---
name: experiment-probe
description: Frame or resume a study, follow its question, and run and record probes when agreed.
license: MIT
disable-model-invocation: true
---

# Experiment

`/experiment <study>` focuses the conversation on a study. An existing study loads without changes; a new name is a working title until the user asks to open the study or accepts its framing for saving. Follow the ask: discussing the premises, a literature overview or successive versions of a figure can be the whole investigation, or part of one that also needs probes.

The study's **direction** is allowed to **drift**. `STUDY.md` is where the study started, and it stays frozen; each probe follows the evidence and the user's choices, wherever that leads. Every move away from the starting direction is logged.

Watch the **axis** throughout. When an ask or result leaves it, use **Off-axis** in `lab-notebook`. Follow the user's stated choice of home; if none was given, settle it before creating anything.

If the user asks “recheck the totals; don't save anything,” inspect the evidence and answer in chat. Leave files alone, including the glossary, library and notebook. For a figure or document they want saved, follow its version convention in its approved home; use a study-local path if there is no such home and the agreed scope covers it. Link the actual version from the relevant notebook context only when useful and in scope. A version is not a probe number.

## Load the study

1. **Pick it.** With a name, load the study's `STUDY.md` and `NOTEBOOK.md` if present; for a new name, see **Open a new study**. Without a name, list the studies (folders under `.science/` with a `STUDY.md`): for each, open or closed, its question, open probes and current direction. Ask which one to load, or the name of a new one.
2. **Orient.** Read `lab-notebook` for the record formats. Follow each stable probe ID's current notebook href and applicable cycle manifests, including unfinished probes in earlier-cycle `active/`; do not assume `probes/NN-<slug>/`. For existing probes, resolve working/data homes and inspect the current batch, which may be empty after rollover. Summarize the question, current direction, evidence, open or partially promoted probes, remaining work and agreed ideas. If records disagree, flag the conflict and suggest `/maintain-science` for review rather than guessing paths or moving records.
   Read the study's `WORK.kanban.md` if present: report relevant ready work, owners and blockers. Use read-only file and history access for a load; leave the checkout, including tool metadata, unchanged.
3. **Before writing to an existing study**, compare the current branch with the notebook's **Branch**. If they differ, ask whether to continue here (update **Branch** in the next study commit) or stop. Show uncommitted changes inside the study and settle how to handle them before writing; leave other sessions' work alone. These checks do not block discussion.

Done when the user has that summary. When their `/experiment` message already asked for something, go on to it.

This session stays with one study. Write only in its agreed scope, including any explicitly approved artifact or shared paths. When an ask belongs to another study (see **Off-axis** in `lab-notebook`), follow the user's choice of home and give `/experiment <other-study>` for a new session.

## Who runs the experiment

Independent sessions can work in the same study without a dispatcher. For an approved grilling handoff, or **every probe start, resume, revision and execution milestone**, use the [study workboard](../lab-notebook/WORKBOARD.md). Publish your own brief, claim only work the user selected, and keep your card current while the probe runs. Cross-session coordination is through the board; each session talks directly to its user.

Within the claiming session, substantial execution may be delegated to **one worker** where supported. The session remains the accountable owner; name one writer for the card and shared records. Give the worker the question, limits, notebook-linked probe, setup and earlier records, owned paths, checks and checkpoint authority.

The worker owns that assignment end to end: run or resume, inspect outputs, organize files, update records and dashboard, verify, and make the scoped local checkpoint when permitted. It returns evidence and caveats, paths and checks, the commit hash or exact blocker, and anything still open. It brings decisions back to the lead instead of expanding the work or asking the user. If only the lead may commit, the worker hands back the verified paths or hunks and the lead checkpoints them under existing authority. If delegation is unavailable or prohibited, the lead does the same work inline.

At meaningful milestones and before pausing, switching probes or handing off, use `lab-notebook` **Commits and tags**. Standing authorization covers verified checkpoints in scope without another permission round, even while a probe is open. Apply those rules to every commit and tag below; when not permitted, report the pending action and why. A local grant does not authorize a publishing hook.

## Open a new study

1. **Frame the question.** Read the material the user gives you, relevant glossary terms and existing library pages. Use `domain-modeling` when a term needs clarification; save a glossary change only within the agreed write scope. In short `grilling` rounds, settle only the premises that matter: the question, starting hypothesis (or “unknown”), system, what an answer would look like and constraints. Stop when you can deliver what the user asked for, not when you can invent a run.
2. **Use the right home for reading.** Check `.science/library/index.md` first. Use `desk-research` for an overview or bibliography to keep; if the request is chat-only, use sources read-only. Reading may settle the question. Return the library page link if there is no saved study.
3. **Open when requested.** Show the framing in chat while it is a draft. When the user asks to open the study or accepts the framing for saving, use an unused slug and write `STUDY.md` and `NOTEBOOK.md` in the `lab-notebook` format. Freeze the accepted starting direction; include **First probe** only if one is already agreed. Fill in the notebook's **Question**, **Branch**, **Current direction**, agreed **Ideas** and relevant **Library** links; the **Map** and **Log** start empty. Checkpoint `<study>: open` and tag `<study>/open` under the existing authorization rules.

Opening alone needs no `probes/` folder or dashboard. If a first probe was requested and agreed, go straight to **Start a probe** and run it in this flow unless the user asked to defer. Otherwise the opening records are sufficient.

## Start a probe

Read `.science/SETUP.md` for the domain, stack, data and compute route before running a probe. If it is missing, tell the user to run `/maintain-science` to configure the repo first.

1. **Choose it with the user.** The next probe comes from the user's ask, the last result's **Suggests**, or the **Ideas** list. When the choice is open (“what should we do next?”), work it out in short `grilling` rounds. A good probe is the **smallest investigation that reduces a relevant uncertainty and updates the working picture**. A written comparison can be a probe when agreed as such. Prefer existing protocol steps and library pages to scratch copies or repeat reading. Check the plan against **Lessons**.
2. **Look at open probes** under **Probe states** in `lab-notebook`. Say what remains. Leave peers' probes and states alone; reconcile only owned, finished work whose results were inspected and recorded.
3. **Claim or resume** under the workboard's shared-write rule. Use the numbering and **Ideas** rules in `lab-notebook`. For a new probe, write **Thread**, **Asked** and **Plan** with **Builds on**, **Expectation**, applicable **Test criterion** and working homes. Add its `open` block and log line, then remove its agreed idea. Resume an existing ID at its notebook-linked location, including inside a cycle. Checkpoint only under repository authorization.
4. **Tell the user** in a few lines what you expect, why, and which uncertainty the probe addresses; say when the expectation is only an agent guess or is unknown. When the plan matches what the user already chose, go straight on; when it departs from it, wait for them.

## Run

Work at the probe's notebook-linked location. Run commands through `SETUP.md`'s environment and compute route. Read shared inputs from authoritative homes and fetch other inputs beside the probe with provenance/fetch instructions (see **Data** in `lab-notebook`). Workflow databases/run outputs stay with the workflow. New user data can enter shared data on instruction; fetched data requires approved promotion.

Keep the agreed work usable as you go. Name or move ordinary working files, group inputs, scripts and outputs, fix affected live references within your ownership, and document what to open and how to rerun it. Do this as part of the experiment without a separate curation request. Use the [move safeguards](../lab-notebook/SKILL.md#moving-working-files); leave a move blocked if it would break a consumer you cannot repair safely. A different purpose is different work: recommend `/curate-probe-tree` when the user wants the layout to reflect a particular way of comparing, presenting or using a probe. Neither kind of organization promotes it.

1. Write the scripts and the probe's `.gitignore` for heavy outputs.
2. Run. Record under **Method** the exact commands, tool versions, seeds and inputs, so the probe reruns from what is committed.
3. A run that crashes or is misconfigured is not a result: fix it and rerun inside the same probe, and note the fix under **Method**.
4. For a long job, submit it, record its ID under **Method**, add a log line and checkpoint (`<study>: probe NN: <slug>: job submitted`). Tell the user what to expect. A later `/experiment <study>` collects and verifies the results, then checkpoints the collection with its own log line.

Done when the outputs needed to answer what was asked exist.

## Record observations now

Read [RESULTS.md](../lab-notebook/RESULTS.md) before looking at the outputs. Then:

1. Record what was actually observed under **Result** and **found**, with sources, figures and caveats. For a valid reported result, write the brief against the original expectation and any pre-run test criterion; use `completed` or `inconclusive` as `lab-notebook` defines them. Partial observations get a milestone, not a forced outcome.
2. In **Reading** and **means**, date and attribute any provisional interpretation to the agent and mark it `[inference]`. If the evidence does not support a reading yet, say what remains unresolved. Update the **Log** and dashboard, verify and checkpoint the result. A comparison or user response is not a prerequisite.
3. Present the finding, key figures and dashboard, uncertainty and any suggested next step. Mention relevant library findings or off-axis questions. Leave the probe open while agreed work remains, even after partial promotion.

## Compare or decide when asked

The user may return in ordinary conversation to one probe, several results, an earlier alternative or a pattern across probes. Resolve the references through the notebook. Compare the relevant observations, criteria, controls and limits; say when they are not comparable. Answer the actual question without scheduling a decision meeting or running another probe.

A request to compare is not a choice. Keep any new interpretation dated, attributed and distinct from measurements; a recommendation is still `[inference]`. If the user makes a clear choice, act on it once within scope without asking them to confirm it. Ask only if the intended choice or its consequences are genuinely ambiguous. Choosing one approach does not by itself drop the others, promote a component or retroactively change an outcome.

Append the dated reading or decision and its basis to each affected probe's **Reading**, cross-linking the other stable IDs. For an immutable record, put the later reading beside its link in the current notebook instead. Keep original observations, expectations, criteria and earlier attributed readings visible. Bring the corresponding **Map** blocks, thread summary and **Log** into agreement; update **Ideas** or **Dead ends** only as decided. If direction changed, update **Current direction** and cite the relevant probes in the **Drift log**. Refresh affected dashboard views and checkpoint the coherent change. A comparison with no new reading or decision needs no record mutation.

Only an explicit drop sets `dropped`. Technical reuse and physical batch rollover require `/promote` and its approved tree. On request, refresh the shared project map with `scientific-map`; keep charts in the study dashboard.

## Fix a probe

When a recorded probe was **run wrong**, resolve its ID through `NOTEBOOK.md` and fix it at that physical record as **Revisions** in `lab-notebook` describes. A record inside a cycle is not missing and is not copied or moved back into the current batch. Preserve other work under its existing authorization.

1. **Identify the fix.** Name the probe, what was wrong, and whether it is a revision or a new probe (see **Revisions** in `lab-notebook`). Proceed on a clear user instruction; if the repair or its scope is uncertain, settle that first.
2. **Fix and rerun** at that recorded location under the same ID. Update current **Method** with the corrected run, preserving captured receipts and frozen statements separately. Keep **Asked**, original **Expectation** and **Test criterion** unchanged.
3. **Show the result again** as above when the outcome or the reading changed; when only the numbers moved, report the fix in a few lines.
4. **Record the revision.** In the README, add a **Revisions** entry: the tag of the wrong version, what was wrong, who caught it, what changed, the outcome before and after. On the probe's block, raise the rev and tag to `<study>/NN-r<R>`, update **found** and **means**, and say in its prose what the fix changed; add a log line and a **Lessons** entry: the rule that would have prevented the mistake. If the lesson holds for the whole repo, ask the user whether it also goes into `.science/SETUP.md`. If the corrected result moves the direction, update it with a **Drift log** entry.
5. **Check what was built on it.** Identify every dependent probe, including spin-offs. Mark the affected blocks you own (`built on NN before its rev N`); give the other study's session the affected IDs and correction rather than editing its records. Record any explicit rerun or keep decisions and ask only about unresolved ones. If the fixed probe was promoted, flag the affected protocol step for a new promotion.
6. Checkpoint the verified fix and affected records only, using the fix message and revision tag in `lab-notebook`.

Done when the correction is recorded, its checkpoint or blocker is reported, and dependent work is marked rerun, kept, or awaiting the user's decision.

## Close the study

If the evidence answers the question, offer to close the study. If the user already asked to close it, record that choice. Account for open work without inventing outcomes. Add the answer or reason for stopping and its basis (probe, source or artifact as applicable) to **Current direction** and the append-only **Outcome** in `STUDY.md`. Checkpoint `<study>: close` and tag it `<study>/close` under the repository's authorization.

When the user stops for the day, checkpoint any remaining coherent work without closing the probe or study. `/experiment <study>` picks up from that record.
