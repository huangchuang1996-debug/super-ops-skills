---
name: fieldwork
description: "Ethnographic interview protocol design, open-ended survey design, and qualitative analysis. Use when: (1) preparing for stakeholder or user interviews, (2) building or improving interview field guides, (3) designing open-ended surveys for executive teams or board members, (4) debriefing after an interview session, (5) analyzing interview transcripts or survey responses for code words, satisficing, emotional arcs, and contradictions, (6) synthesizing findings across multiple interviews or survey rounds, (7) auditing interview or survey questions for anti-patterns or taxonomy imbalance, (8) improving an existing research protocol, interview guide, or survey, (9) the user says 'prepare for interview', 'build a field guide', 'design a survey', 'debrief', 'analyze this transcript', 'synthesize interviews', 'audit my questions', 'improve this protocol', or invokes /fieldwork. Each phase works independently; no lifecycle sequence is required. NOT for topic research (use /research), generic UX scripts (use /design-research:interview), or general strategic analysis."
---

# Fieldwork

Ethnographic interview protocol design, open-ended survey design, and qualitative analysis. Six phases map to the research lifecycle. Invoke with a phase name or let context determine the phase.

Source methodology: Steve Portigal, *Interviewing Users: How to Uncover Compelling Insights* (Rosenfeld Media). Additional concepts cited inline (Herbert Simon's satisficing, etc.). This skill encodes Portigal-style fieldwork practice into an executable protocol; it is a study aid and applied workflow, not a substitute for the book.

## Phase Dispatch

Each phase works independently. There is no required sequence. Use whichever phase fits the task at hand.

- **`/fieldwork prepare`** → Phase 1: Assumption Audit + Field Guide
- **`/fieldwork survey`** → Phase 2: Open-Ended Survey Design
- **`/fieldwork debrief`** → Phase 3: Structured Debrief
- **`/fieldwork analyze-transcript`** → Phase 4a: Interview Transcript Analysis
- **`/fieldwork analyze-survey`** → Phase 4b: Survey Response Analysis
- **`/fieldwork analyze`** → auto-detect data type, then dispatch to Phase 4a or 4b (see Data-type detection below)
- **`/fieldwork synthesize`** → Phase 5: Cross-Source Synthesis
- **`/fieldwork audit`** → Phase 6: Question Taxonomy Audit
- **`/fieldwork improve`** + existing protocol/guide/survey → Review and improve an existing research instrument using the question taxonomy and anti-pattern checks. This is Phase 6 applied to a complete document with specific rewrite suggestions rather than just a report.
- No phase specified → infer from context, or ask

Each phase produces a dated markdown artifact in the project's `research/` directory (create if needed).

## Data-type detection (load-bearing, applies before any analyze phase)

The skill must identify what kind of input it has before applying analytical moves. Interview moves on survey data and survey moves on interview data both produce wrong-shape output.

**Detection cues:**

| Input shape | Signal | Phase to dispatch |
|---|---|---|
| Multi-participant CSV, spreadsheet, Google Form export, one row per respondent with columns for each question | Survey | Phase 4b |
| Single-participant document, alternating speakers, narrative flow, conversational pacing | Interview transcript | Phase 4a |
| Multiple separate transcripts in one batch | Run Phase 4a per transcript, then Phase 5 | |
| Mixed (e.g., a survey CSV plus several transcripts) | Phase 4a + 4b separately, then Phase 5 | |

**When the data type is ambiguous, ask the user before dispatching.** Silently running Phase 4a on survey data is the May 2026 TRUE failure mode this rule exists to prevent.

**Scaled responses are optional, not required.** Every survey has open-text responses; not every survey has Likert or other scaled responses. Scaled responses are the exception, not the default (most clients request open-text-only surveys). Survey-analysis phase moves must work on open-text alone; scaled-response moves activate conditionally when scaled data is present.

## Cross-phase generation discipline (load-bearing)

These rules apply to every analyze phase before output is produced.

**Proactive engagement-context loading.** Before producing analysis, look in the input file's directory and adjacent parent directories for engagement-context files. Conventional names: `PROJECT-STATUS.md`, `CLAUDE.md`, `README.md`, `engagement-context.md`, `project-status.md`, `STATUS.md`. If found, read them. The engagement context (who the client is, what session is coming up, what decisions are in play, who the named stakeholders are, what the consulting contract covers) shapes how findings should be framed and which tensions matter most for the immediate next step. Running analysis against the raw data file alone, with no engagement context, produces output that is technically correct but lands in the wrong shape for what the user is actually preparing for.

**Length governance scales with sample size.** Output length scales with the volume of input substance, not with a fixed template. For surveys with under 10 respondents, compress: lead with the load-bearing findings, skip exhaustive question-by-question dumps where the substance is thin, prefer signal density over completeness. For larger samples (10+ respondents), the full substance-first template earns its place. Target: 1,200-2,500 words for small samples, 2,500-4,500 for medium, 4,500+ only when the input truly warrants it.

**Volunteer the next-step question.** When the analysis surfaces a tension that intersects an upcoming engagement decision visible from the engagement-context files (a session in N days, an opening of a branch, a board vote, a planning retreat), name the question that tension poses for the immediate next step. The fieldwork skill's job is substance, not strategy, but when substance directly bears on an imminent decision, surfacing the connection is part of the substance work.

**Generation-time voice discipline.** No em dashes in produced prose; restructure with periods, commas, or parentheses at generation time, not as a post-pass scrub. No "should" prescriptions in analyst prose; use conditional framing ("if X, then Y") or describe what the framework requires. No "deep dive," no "dive into," no "honestly" qualifier. These rules fire at generation; the final-pass check is a backstop, not the primary defense.

**Pre-flight check.** Before producing the analysis artifact, emit a brief plan to the conversation: the input detected, the phase to dispatch, the analytical moves to run, the engagement-context files found and used, the output shape and length target, and the expected confidence level. Give the user a beat to redirect before output is produced. The plan is short (5-10 lines); it is not a deliverable, it is a checkpoint.

**Reasoning trace appended to output.** At the end of every analyze-phase output, append a brief reasoning trace: which patterns were tested at what evidence level, which patterns were dropped or downgraded and why, which library or stored patterns were considered and rejected, which engagement-context files were read. The trace is brief (10-20 lines) and lives at the bottom of the output file under "Reasoning trace."

## Phase 1: Prepare (Assumption Audit + Field Guide)

Two sequential steps: surface assumptions, then build the guide.

### Step 1: Brain Dump

Ask about the upcoming interview(s):
- Who is the participant? (role, context, relationship to the topic)
- What do you already believe about their perspective?
- What outcome are you hoping for? (surface the bias)
- What would genuinely surprise you?

Pull from existing project files if available: look for `assumptions-log.md`, prior interview notes, strategy documents.

Format beliefs as testable hypotheses:

```markdown
## Pre-Interview Assumptions -- [Participant] -- YYYY-MM-DD

| # | Assumption | Confidence | How to Test |
|---|-----------|------------|-------------|
| 1 | They will frame growth as member count | 70% | Ask about success metrics sequence |
| 2 | Digital banking is low priority | 40% | Exception question: last tech investment |
```

### Step 2: Field Guide Generation

Build a field guide (not a script) organized by the 7-stage interview arc. See [references/interview-arc.md](references/interview-arc.md).

For each section:
1. Write questions drawn from the full question taxonomy. See [references/question-taxonomy.md](references/question-taxonomy.md).
2. Tag each question with its taxonomy type: `[sequence]`, `[exception]`, `[contrast]`, etc.
3. Include 2-3 probe options per question for thin answers.
4. Add transition phrases between sections.

After generating, run an automatic taxonomy audit:
- Count questions by type. Flag if any single type exceeds 40% or if sequence, exception, and contrast questions are all missing.
- Flag anti-patterns. See [references/anti-patterns.md](references/anti-patterns.md).
- Print a brief taxonomy balance report.

If prior interviews exist, note which questions to retire and which new threads to add.

Output: `research/YYYY-MM-DD-[participant]-field-guide.md`

## Phase 2: Survey Design

Design open-ended surveys for executive teams, board members, or other stakeholder groups. Questions should surface behavior and perspective, not collect opinions or ratings.

Ask about the survey context:
- Who will take this survey? (roles, number of respondents, relationship to each other)
- What do you want to learn? (translate into research questions)
- How will responses be used? (strategy session input, board report, engagement baseline)
- What format? (Google Form, email, paper)

### Survey Design Principles

1. **Open-ended by default.** Prioritize exploration over measurement. Avoid Likert scales, multiple choice, and rating questions unless there is a specific reason to include them. Ask "Describe a time when..." rather than "Rate your satisfaction with..."

2. **Draw from the question taxonomy.** Use sequence questions ("Walk us through how you typically..."), specific example questions ("Think of the most recent time..."), exception questions ("Describe a situation where the usual approach did not work"), and contrast questions ("How has this changed over the past few years?"). See [references/question-taxonomy.md](references/question-taxonomy.md).

3. **Avoid scooping.** Do not ask "What features would you want?" or "What would you change?" Instead ask about experiences, processes, and moments of friction. The solutions are the consultant's job.

4. **Question order follows the arc.** Start with easy, factual questions (role, tenure, context). Build to experiential questions. End with reflective and projective questions ("Looking ahead..." or "If you could redesign...").

5. **Keep it short.** Executive time is expensive. 8-12 questions maximum. Each question should earn its place.

6. **Include framing text.** Write a brief introduction that sets context, explains how responses will be used, and gives permission for candor ("There are no right or wrong answers. We are looking for your honest perspective.").

### Output Structure

Generate a complete survey document with:
- Introduction text (context, confidentiality, estimated time)
- Questions with taxonomy tags and the research question each one addresses
- Closing text (what happens next, who to contact with questions)
- A brief taxonomy balance check

Run the Phase 6 audit automatically on the generated questions.

Output: `research/YYYY-MM-DD-[audience]-survey.md`

## Phase 3: Debrief

Run immediately after a session. Accept notes or transcript excerpts.

Prompt through these items (one at a time):

1. **Surprises:** What did the participant say that you did not expect?
2. **Assumption check:** Review pre-interview assumptions if they exist. Which confirmed? Which broken? Which untested?
3. **Doorknob moment:** Did anything significant surface in the last few minutes?
4. **Unfinished threads:** What did you want to follow up on but ran out of time?
5. **Emotional cues:** Moments of strong emotion, laughter, frustration, notable body language?
6. **Field guide feedback:** Which questions worked? Which fell flat?
7. **Design provocation:** "What would we design for this user?" Portigal's core debrief question. Answer it, but treat the answer as hypothetical, speculative, and easily discarded. It is a way to start making sense of the interview, not a design decision.

Portigal's debrief worksheet itself is lighter than the full list above: it centers on initial thoughts, surprises, changes for the next interview, and the design-provocation question. Items 2-5 are this skill's extensions for a consulting context. The one rule Portigal is firm on: debrief right after the session, over food or a drink, before the interviews blur together.

Generate two outputs:

**Debrief document** (for the researcher):
- Structured capture of all six items
- Updated assumption status table (if assumptions file exists)
- Questions to add to the field guide for the next session

**Topline report** (for stakeholders, shareable same-day):
- 3-5 key observations, each with a "so what" implication
- 1-2 direct quotes capturing something essential
- One surprise or reframe
- Questions still open (what the session raised but did not answer)
- Under 300 words. Informal tone. No methodology jargon.

Portigal frames the topline as early impressions, not formal analysis: "a chance to share stories and initial insights from the fieldwork; to discuss what jumped out at us and list questions we still have." Set that expectation in the report so nobody treats it as final findings and runs off to implement. The word cap and the "so what" framing are this skill's tightening for time-poor executives; the early-impressions stance and the open-questions list are Portigal's.

Output: `research/YYYY-MM-DD-[participant]-debrief.md` and `research/YYYY-MM-DD-[participant]-topline.md`

## Phase 4a: Analyze Interview Transcript

For single-participant interview transcripts with narrative flow. Use this phase when one person is talking, the conversation has a temporal arc, and the analytical moves can take advantage of conversational density.

Accept a full transcript (pasted, file path, or Google Doc link). See [references/analysis-moves.md](references/analysis-moves.md) for detailed definitions of each analytical move.

Produce an annotated analysis:

1. **Code words** -- Participant-specific language carrying meaning the surface reading misses. For each: the term, likely meaning, evidence, and why it matters.

2. **Satisficing signals** -- Moments of tolerating friction or accepting suboptimal solutions. These are latent needs, not stated ones.

3. **Sequence data** -- How the participant described processes and timelines. Extract the actual sequence rather than their summary of it.

4. **Emotional arc** -- Map shifts in energy, enthusiasm, frustration, or guardedness. Note where the tipping point occurred (the shift from Q&A to storytelling).

5. **Contradictions** -- Where the participant said one thing early and something different later, or where stated behavior contradicts described behavior.

6. **Key quotes** -- Verbatim. Preserve participant language exactly.

7. **Scooping check** -- Flag moments where the conversation drifted into feature requests. Note the underlying need behind each request.

Output: `research/YYYY-MM-DD-[participant]-analysis.md`

## Phase 4b: Analyze Survey Responses

For multi-respondent survey data (CSV, spreadsheet, form export). Surveys have different analytical affordances than interview transcripts: multiple respondents, no narrative arc, no temporal flow, and (usually) shorter individual answers. Apply survey-specific moves; do not stretch interview moves where they don't fit.

Accept a survey (CSV, spreadsheet, Google Form export, or pasted text with clear respondent-and-answer structure). Identify respondent groupings (board vs executive, department, tenure, etc.) before analysis.

**Default analytical moves (always apply):**

1. **Section 1 -- Substance first.** For each meaningful question domain, capture what respondents actually said. Verbatim quotes named to respondents. Group respondents by role (board, executive, staff, etc.) so the reader can see what each group put on the table. Do not adjudicate or cluster yet; that's Section 2.

2. **Cross-respondent clustering.** What clusters of answers emerge across respondents? Where do groups converge? Where do they diverge in framing, language, or focus? Name the clusters by their substantive content, not by group labels.

3. **Between-group divergence.** When respondents are grouped (board vs executive, etc.), where do the groups diverge on the same question? Name the divergence with evidence: which question, which group said what, and at what scale of disagreement. When scaled responses are present, include the numeric delta; when only open-text is present, characterize the divergence qualitatively.

4. **Code words and recurring phrases.** Terms that appear repeatedly across respondents within a group, or that are used differently between groups. Surveys have less repetition than interviews, so flag code words at lower confidence than transcript analysis would.

5. **Contradictions.** Where one respondent's framing contradicts another's, or where a group's stated framing contradicts their stated operational reality, or where high-rated questions and open-text answers tell different stories.

6. **Tensions worth surfacing.** Strategic tensions the survey reveals that aren't already named directly by respondents.

7. **What the data does not tell us.** Explicit list of gaps, missing perspectives, unanswered questions, and data that would change the analysis.

**Conditional moves (apply only when scaled responses are present):**

- **Likert deltas / scale divergence.** When the survey includes Likert or other scaled responses, compute group means and deltas, and use scaled responses to triangulate open-text answers. Flag the largest deltas as primary divergence signals.
- **Scale-vs-text consistency check.** Where a group rates something high quantitatively but expresses concern qualitatively (or vice versa), name the inconsistency.

**Moves that do NOT apply to surveys (skip):**

- Emotional arc mapping (no temporal flow in survey responses)
- Tipping-point detection (no narrative pacing)
- Sequence extraction (survey questions don't unfold as a participant's described process)

**Pattern-evidence threshold (load-bearing, with small-sample exception).** A pattern, code word, or tension can only be named as a finding when 3+ distinct evidence items from different respondents support it. Single-respondent mentions are flagged as "hypothesis pending more inputs" or dropped.

*Small-sample exception (narrow).* When the survey has under 10 respondents, a 2-respondent pattern may be elevated to a finding ONLY when at least one supporting respondent carries explicit role-relevant authority for that specific claim (long-tenured institutional memory on a historical observation, named domain expertise on a technical question, named operational responsibility on a process claim). Each use of the exception must state inline: "Asserted on 2 respondents under the small-sample exception because [name] is [role-relevant authority claim]." Do not stretch this exception to backfill weak patterns.

**Asymmetric naming is itself a finding.** When 2+ respondents name a specific colleague, dynamic, or behavior by name or role, and the named subject's own answers do not engage that frame in any form, surface the asymmetry as data, not as missing data: "X named by N respondents; X's own response does not address this frame." Do not fill the silence with analyst inference about what the named subject would say.

**Output structure:**

```markdown
# [Client] Survey Fieldwork Analysis
**Date:** YYYY-MM-DD
**Source:** [file path or paste source]
**Respondents:** N total ([breakdown by group])
**Method:** Fieldwork survey-analysis phase (Likert triangulation: [yes/no based on data])

## Section 1: What Respondents Put on the Table
[Substance by question domain, verbatim quotes named to respondents, grouped by role.]

## Section 2: Patterns, Tensions, Divergences
[Cross-respondent clustering, between-group divergence with evidence, code words, contradictions, tensions.]

## Section 3: What the Data Does Not Tell Us
[Gaps, missing perspectives, unanswered questions.]
```

Output: `research/YYYY-MM-DD-[client]-survey-analysis.md`

## Phase 5: Synthesize

Accept multiple interview files (analyses, debriefs, transcripts, or notes). Read all provided files first.

This phase produces synthesis, not summary. Analysis breaks larger pieces into smaller ones. Synthesis combines multiple pieces into new meaning that did not exist in any single interview.

Generate:

1. **Themes** -- Patterns across 2+ interviews. For each: title, evidence base (which participants, which moments), and a tension or nuance within the theme.

2. **Tensions** -- Where participants disagree or where one person's experience contradicts another's. Often more valuable than agreement.

3. **Implications** -- For each theme or tension, an "if this is true, then..." statement. Push toward what should change.

4. **Opportunity statements** -- Framed as "How might we..." or "What if..." rather than recommendations.

5. **Unresolved questions** -- What the research surfaced but did not answer.

6. **Counter-narrative** -- The strongest alternative interpretation of the same data. Which data points do the primary themes not account for?

Output: `research/YYYY-MM-DD-synthesis.md`

## Phase 6: Audit Questions

Accept any list of interview questions. Audit against the question taxonomy and anti-pattern catalog.

### Taxonomy Balance

Classify each question by type (see [references/question-taxonomy.md](references/question-taxonomy.md)). Report the distribution with flags for imbalances:

- Flag types at 0% as MISSING
- Flag types below 5% as LOW
- Flag types above 40% as HIGH (over-indexed)

### Anti-Pattern Scan

Flag each detected anti-pattern with the specific question, what is wrong, and a rewritten alternative. See [references/anti-patterns.md](references/anti-patterns.md).

### Recommendations

List 3-5 specific questions to add, drawn from underrepresented taxonomy types, grounded in the research context.

Output: `research/YYYY-MM-DD-question-audit.md`

## Cross-Phase Conventions

- All outputs go to `research/` in the current project directory.
- Use the participant's role or name in filenames when applicable.
- When a pre-interview assumptions file exists, later phases should reference it.
- When prior interviews exist, note connections and evolution.
- Preserve participant language in all quotes. Never paraphrase quotes.
