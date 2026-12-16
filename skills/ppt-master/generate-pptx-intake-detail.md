# Generate PPTX — Intake Detail (Steps 1–2)

Detail for [`workflows/generate-pptx.md`](workflows/generate-pptx.md). Open when a Step 1 source is CSV/TSV or a wide dataset, an image may need orientation correction, a DOCX/PPTX carries EMF/WMF, or Step 2 import/log semantics matter.

## Step 1 nuances

- **CSV / TSV**: read directly as a plain-text table source. A wide public dataset (World Bank, OECD, Eurostat) — a converted workbook too — is first sliced to the needed rows and columns with a short Python snippet, never read whole. The same read-only snippet over the archived source may fill chart and table values, adding no figure the source lacks.
- **Dispatcher flags**: `source_to_md.py` writes standard Markdown plus a conversion profile beside each source. Use `-t <type>` only when detection is ambiguous and `-o` only when a specific output location is required (an output directory for multiple or directory inputs). PPTX sources also receive standard intake in `<project>/analysis/` after Step 2. Backend details: [`scripts/docs/conversion.md`](scripts/docs/conversion.md); its § Image Orientation Review applies when the user requests correction, converted text asks for rotated viewing, or a downloaded asset is visibly sideways (never launch its legacy HTML tool).
- **EMF/WMF from DOCX/PPTX**: embedded Office vectors land in `images/` with `image_manifest.json` as first-class §VIII assets. Never convert them to PNG; export embeds them at full vector fidelity, and a blank browser preview is expected ([`scripts/docs/project.md`](scripts/docs/project.md); export behavior in [`scripts/docs/svg-pipeline.md`](scripts/docs/svg-pipeline.md)).

## Step 2 workflow log and import rules

**Workflow log**: initialization creates `<project_path>/validation/workflow.log`; later project-scoped Python tools record their command envelopes there automatically (prefix `PPT_MASTER_PROJECT_PATH="<project_path>"` when a helper's arguments do not identify the project). Append one concise note with `python3 ${SKILL_DIR}/scripts/workflow_log.py <project_path> "<detail>"` only for a material handoff, rework reason, approved exception, or manual recovery with no owning command output. The log is cold audit evidence, never read during generation.

**Import rules**: pass the source path together with the Markdown Step 1 wrote beside it (a same-stem Markdown suppresses re-conversion and is imported with its sidecar and assets; the source alone is archived and converted again), both locations when `-o` wrote it elsewhere, and only the research pair when Topic Research ran (its facts JSON is imported as a file; no URL is fetched). Copy/move semantics, bitmap archiving, and the PPTX intake bundle it writes under `analysis/` (`<stem>.identity.json`, `<stem>.slide_library.json`, `source_profile.json`) are in [`scripts/docs/project.md`](scripts/docs/project.md). Those artifacts are source facts and recommendation candidates, not replica constraints; Beautify stays single-deck.
