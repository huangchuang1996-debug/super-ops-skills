# Skill authoring — examples and platform detail

Worked examples behind [anthropic-best-practices.md](anthropic-best-practices.md). Open this when writing or reviewing a concrete SKILL.md and you want a model to copy, or when checking the platform-specific notes at the end.

## Contents
- Concise vs verbose
- Degrees of freedom: examples
- Names and descriptions: examples
- Progressive disclosure: directory and the three patterns
- Nested references and tables of contents
- Workflows and feedback loops: full examples
- Time-sensitive content and terminology
- Template, examples, and conditional-workflow patterns
- Evaluation format and iterating with Agent A / Agent B
- Executable code: error handling, constants, utility scripts
- Visual analysis and plan-validate-execute
- Package dependencies, runtime, and next-step links

## Concise vs verbose

Good (~50 tokens) — assumes the agent knows what PDFs and libraries are:

````markdown
## Extract PDF text

Use pdfplumber for text extraction:

```python
import pdfplumber

with pdfplumber.open("file.pdf") as pdf:
    text = pdf.pages[0].extract_text()
```
````

Bad (~150 tokens): explains that PDF means Portable Document Format, that many libraries exist, that pdfplumber is recommended, that it must be installed with pip, and only then shows the code.

## Degrees of freedom: examples

High freedom (text instructions; multiple approaches valid, context decides):

```markdown
## Code review process
1. Analyze the code structure and organization
2. Check for potential bugs or edge cases
3. Suggest improvements for readability and maintainability
4. Verify adherence to project conventions
```

Medium freedom (pseudocode or parameterised script; preferred pattern, some variation):

```python
def generate_report(data, format="markdown", include_charts=True):
    # Process data
    # Generate output in specified format
    # Optionally include visualizations
```

Low freedom (exact script; fragile, consistency critical, fixed sequence):

````markdown
## Database migration
Run exactly this script:
```bash
python scripts/migrate.py --verify --backup
```
Do not modify the command or add additional flags.
````

## Names and descriptions: examples

Gerund names: "Processing PDFs", "Analyzing spreadsheets", "Managing databases", "Testing code", "Writing documentation". Acceptable: noun phrases ("PDF Processing") or action forms ("Process PDFs"). Avoid vague ("Helper", "Utils", "Tools"), overly generic ("Documents", "Data", "Files"), and inconsistent patterns within a collection.

Effective descriptions — third person, what it does plus when to use it, with key terms:

```yaml
description: Extract text and tables from PDF files, fill forms, merge documents. Use when working with PDF files or when the user mentions PDFs, forms, or document extraction.
description: Analyze Excel spreadsheets, create pivot tables, generate charts. Use when analyzing Excel files, spreadsheets, tabular data, or .xlsx files.
description: Generate descriptive commit messages by analyzing git diffs. Use when the user asks for help writing commit messages or reviewing staged changes.
```

Vague, avoid: "Helps with documents", "Processes data", "Does stuff with files". Also avoid first/second person: "I can help you process Excel files", "You can use this to process Excel files".

## Progressive disclosure: directory and the three patterns

A grown skill directory:

```
pdf/
├── SKILL.md              # Main instructions (loaded when triggered)
├── FORMS.md              # Form-filling guide (loaded as needed)
├── reference.md          # API reference (loaded as needed)
├── examples.md           # Usage examples (loaded as needed)
└── scripts/
    ├── analyze_form.py   # Utility script (executed, not loaded)
    ├── fill_form.py      # Form filling script
    └── validate.py       # Validation script
```

Pattern 1 — high-level guide with references. SKILL.md holds the quick start and points onward; agents load the linked files only when needed:

```markdown
---
name: PDF Processing
description: Extracts text and tables from PDF files, fills forms, and merges documents. Use when working with PDF files or when the user mentions PDFs, forms, or document extraction.
---
# PDF Processing
## Quick start
Extract text with pdfplumber: [code]
## Advanced features
**Form filling**: See [FORMS.md](FORMS.md) for complete guide
**API reference**: See [REFERENCE.md](REFERENCE.md) for all methods
**Examples**: See [EXAMPLES.md](EXAMPLES.md) for common patterns
```

Pattern 2 — domain-specific organisation. A sales question loads only the sales schema, not finance or marketing:

```
bigquery-skill/
├── SKILL.md (overview and navigation)
└── reference/
    ├── finance.md (revenue, billing metrics)
    ├── sales.md (opportunities, pipeline)
    ├── product.md (API usage, features)
    └── marketing.md (campaigns, attribution)
```

SKILL.md lists each dataset with its file and shows quick grep searches, e.g. `grep -i "revenue" reference/finance.md`.

Pattern 3 — conditional details. Basic content inline, advanced content linked:

```markdown
# DOCX Processing
## Creating documents
Use docx-js for new documents. See [DOCX-JS.md](DOCX-JS.md).
## Editing documents
For simple edits, modify the XML directly.
**For tracked changes**: See [REDLINING.md](REDLINING.md)
**For OOXML details**: See [OOXML.md](OOXML.md)
```

## Nested references and tables of contents

Too deep: SKILL.md → advanced.md → details.md → the actual information. Agents may preview with `head -100` instead of reading whole files. One level deep instead: SKILL.md links directly to advanced.md, reference.md, and examples.md.

Reference file over 100 lines, with contents list so a partial read still shows the scope:

```markdown
# API Reference
## Contents
- Authentication and setup
- Core methods (create, read, update, delete)
- Advanced features (batch operations, webhooks)
- Error handling patterns
- Code examples
```

## Workflows and feedback loops: full examples

Research synthesis (no code) — copyable checklist, then a step section each:

```
Research Progress:
- [ ] Step 1: Read all source documents
- [ ] Step 2: Identify key themes
- [ ] Step 3: Cross-reference claims
- [ ] Step 4: Create structured summary
- [ ] Step 5: Verify citations
```

Step detail: read everything in `sources/` noting main arguments and evidence; look for recurring themes and agreements/disagreements; verify each major claim appears in the sources and note which supports it; organise by theme with claim, evidence, and conflicting viewpoints; check every claim cites the right source, returning to Step 3 if citations are incomplete.

PDF form filling (with code):

```
Task Progress:
- [ ] Step 1: Analyze the form (run analyze_form.py)
- [ ] Step 2: Create field mapping (edit fields.json)
- [ ] Step 3: Validate mapping (run validate_fields.py)
- [ ] Step 4: Fill the form (run fill_form.py)
- [ ] Step 5: Verify output (run verify_output.py)
```

Each step names its command and artefact (`python scripts/analyze_form.py input.pdf` extracts fields to `fields.json`, and so on); if verification fails, return to Step 2.

Feedback loop without code — the style guide is the validator: draft following STYLE_GUIDE.md; review against a checklist (terminology consistency, example format, required sections present); if issues, note each with its section reference, revise, and review again; only proceed when all requirements are met, then finalise.

Feedback loop with code — document editing: edit `word/document.xml`; validate immediately with `python ooxml/scripts/validate.py unpacked_dir/`; on failure review the error, fix the XML, rerun; only proceed when validation passes; rebuild with `python ooxml/scripts/pack.py unpacked_dir/ output.docx`; test the output.

## Time-sensitive content and terminology

Bad: "If you're doing this before August 2025, use the old API. After August 2025, use the new API." Good: current method first, legacy collapsed under "Old patterns":

```markdown
## Current method
Use the v2 API endpoint: `api.example.com/v2/messages`
## Old patterns
<details>
<summary>Legacy v1 API (deprecated 2025-08)</summary>
The v1 API used: `api.example.com/v1/messages`
This endpoint is no longer supported.
</details>
```

Terminology: always "API endpoint", "field", "extract" — not a mix of "URL / API route / path", "box / element / control", "pull / get / retrieve".

## Template, examples, and conditional-workflow patterns

Strict template (API responses, data formats): "ALWAYS use this exact template structure" — title, executive summary, key findings with data, recommendations. Flexible template: "Here is a sensible default format, but use your best judgment" — same skeleton, sections adjusted as the analysis requires.

Examples pattern — input/output pairs, as in regular prompting:

```
Input: Added user authentication with JWT tokens
Output: feat(auth): implement JWT-based authentication
        Add login endpoint and token validation middleware

Input: Fixed bug where dates displayed incorrectly in reports
Output: fix(reports): correct date formatting in timezone conversion
        Use UTC timestamps consistently across report generation

Input: Updated dependencies and refactored error handling
Output: chore: update dependencies and refactor error handling
        - Upgrade lodash to 4.17.21
        - Standardize error response format across endpoints
```

Follow this style: type(scope): brief description, then detailed explanation.

Conditional workflow — branch at the decision point:

```markdown
## Document modification workflow
1. Determine the modification type:
   **Creating new content?** → Follow "Creation workflow" below
   **Editing existing content?** → Follow "Editing workflow" below
2. Creation workflow: use docx-js, build from scratch, export to .docx
3. Editing workflow: unpack, modify XML directly, validate after each change, repack
```

If workflows grow large, push them into separate files and tell the agent which file to read for the task at hand.

## Evaluation format and iterating with Agent A / Agent B

Evaluation structure:

```json
{
  "skills": ["pdf-processing"],
  "query": "Extract all text from this PDF file and save it to output.txt",
  "files": ["test-files/document.pdf"],
  "expected_behavior": [
    "Successfully reads the PDF file using an appropriate PDF processing library or command-line tool",
    "Extracts text content from all pages in the document without missing any pages",
    "Saves the extracted text to a file named output.txt in a clear, readable format"
  ]
}
```

The source guide notes Anthropic did not provide a built-in way to run these evaluations; users build their own system, and the evaluations are the source of truth for effectiveness. Treat that platform claim as dated — check current tooling before relying on it.

Creating a skill with Agent A (the author instance), tested by Agent B (a fresh instance with the skill loaded):

1. Complete a task without a skill, noticing what context, preferences, and procedural knowledge you keep supplying.
2. Identify the reusable pattern — e.g. in a BigQuery analysis: table names, field definitions, filtering rules ("always exclude test accounts"), common query patterns.
3. Ask Agent A to create the skill capturing that pattern, schemas, naming conventions, and rules. Modern agents understand the skill format natively; no special system prompt or "writing skills" skill is needed.
4. Review for conciseness: "Remove the explanation about what win rate means — the agent already knows that."
5. Improve information architecture: "Organize this so the table schema is in a separate reference file. We might add more tables later."
6. Test on similar tasks with Agent B; observe whether it finds the right information, applies rules, and succeeds.
7. Iterate from observation: "When the agent used this Skill, it forgot to filter by date for Q4. Should we add a section about date filtering patterns?"

Iterating on an existing skill: use it in real workflows with Agent B, not test scenarios; observe where it struggles (e.g. a regional sales report that forgot to filter test accounts despite the rule); bring Agent A the current SKILL.md plus the specific observation ("the Skill mentions filtering, but maybe it's not prominent enough?"); apply suggestions such as reorganising for prominence or stronger language ("MUST filter" instead of "always filter"); test again; repeat. Gather team feedback: does it activate when expected, are instructions clear, what is missing?

## Executable code: error handling, constants, utility scripts

Handling errors explicitly:

```python
def process_file(path):
    """Process a file, creating it if it doesn't exist."""
    try:
        with open(path) as f:
            return f.read()
    except FileNotFoundError:
        print(f"File {path} not found, creating default")
        with open(path, 'w') as f:
            f.write('')
        return ''
    except PermissionError:
        print(f"Cannot access {path}, using default")
        return ''
```

Bad: `return open(path).read()` with a comment to let the agent figure it out.

Justified constants, with the reasoning in comments:

```python
# HTTP requests typically complete within 30 seconds
# Longer timeout accounts for slow connections
REQUEST_TIMEOUT = 30

# Three retries balances reliability vs speed
# Most intermittent failures resolve by the second retry
MAX_RETRIES = 3
```

Bad: `TIMEOUT = 47  # Why 47?` and `RETRIES = 5  # Why 5?`

Utility scripts section, with command and output format per script:

````markdown
**analyze_form.py**: Extract all form fields from PDF
```bash
python scripts/analyze_form.py input.pdf > fields.json
```
Output format: {"field_name": {"type": "text", "x": 100, "y": 200}, ...}

**validate_boxes.py**: Check for overlapping bounding boxes
```bash
python scripts/validate_boxes.py fields.json
# Returns: "OK" or lists conflicts
```

**fill_form.py**: Apply field values to PDF
```bash
python scripts/fill_form.py input.pdf fields.json output.pdf
```
````

Too many options: "You can use pypdf, or pdfplumber, or PyMuPDF, or pdf2image, or..." Default with escape hatch: "Use pdfplumber for text extraction. For scanned PDFs requiring OCR, use pdf2image with pytesseract instead."

Assuming installation: not "Use the pdf library to process the file", but "Install required package: `pip install pypdf`, then use it: `from pypdf import PdfReader`".

## Visual analysis and plan-validate-execute

When inputs render as images, have the agent look at them:

```markdown
## Form layout analysis
1. Convert PDF to images: `python scripts/pdf_to_images.py form.pdf`
2. Analyze each page image to identify form fields
3. The agent can see field locations and types visually
```

You have to write the conversion script yourself.

Plan-validate-execute: updating 50 form fields from a spreadsheet, the agent might reference non-existent fields, create conflicting values, or miss required fields, so add an intermediate `changes.json` validated before applying (analyze → create plan file → validate plan → execute → verify). A verbose validator error: "Field 'signature_date' not found. Available fields: customer_name, order_total, signature_date_signed".

## Package dependencies, runtime, and next-step links

Platform limits in the source guide (check current docs before relying on them): on claude.ai, packages can be installed from npm and PyPI and pulled from GitHub; through the Anthropic API there is no network access and no runtime package installation. List required packages in SKILL.md and verify availability in the [code execution tool documentation](https://platform.claude.com/docs/en/agents-and-tools/tool-use/code-execution-tool).

Descriptive names and domain directories: `form_validation_rules.md`, not `doc2.md`; `reference/finance.md`, not `docs/file1.md`. Architecture background: [How Skills work](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview#how-skills-work).

Next steps from the source guide: [Get started with Agent Skills](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/quickstart), [Use Skills in Claude Code](https://code.claude.com/docs/en/skills), [Use Skills with the API](https://platform.claude.com/docs/en/build-with-claude/skills-guide).
