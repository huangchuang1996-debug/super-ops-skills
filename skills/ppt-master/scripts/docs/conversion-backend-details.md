# Conversion Backend Details

Detail for [`conversion.md`](conversion.md). Open when a backend's edge-case behavior matters — literal-text escaping, PDF table/header extraction, DOCX/EPUB/HTML/notebook and Pandoc-fallback normalization, or PowerPoint chart transcription — not for ordinary conversion runs.

## Office literal-text escaping

- Office literal text is escaped before Markdown structures are composed:
  XLSX strings and DOCX/PPTX table text retain literal markup, HTML tags, and
  entities without creating links or image dependencies. DOCX body text shares
  the same selective backslash escaping: `<` before an ASCII letter, `/`, `!`,
  or `?`, and `&` starting a named or numeric entity are protected; other `&`,
  `<`, and `>` remain readable as written. No HTML entities are introduced.
  Native hyperlinks, footnotes, and equations retain their generated Markdown syntax.

## PDF extraction internals (`pdf_to_md.py`)

Embedded image soft masks are combined into PNG alpha, resizing grayscale
masks to the base image dimensions when necessary. If Pillow is unavailable
or the image/mask cannot be decoded, `[WARN]` explains how to retry and the
opaque base image is retained; the rest of the document still converts.

Detected table cells use the page text's character order and spaces, preserving
decimal punctuation and real line breaks without depending on PyMuPDF's table
text regrouping. Ruled, partially ruled, and caption/continuation text tables
share this extraction; merged-cell gaps stay empty rather than repeating values.
On 90°/270° pages, table detection and character assignment use a temporary
native page in display coordinates; final table bounds map back to the original
text coordinates. The source page geometry stays intact. The 0°/180° path is unchanged.

Header/footer filtering classifies text in the page's rotated display coordinates.
Only text wholly inside the top or bottom 15% band is eligible; repeated noise
stays specific to its band, and boundary-crossing text remains intact.
The original display frame is retained for this filtering even if the table
detector changes the page's crop origin.

## Document backend internals (`doc_to_md.py`)

Native path (no external binary required):
- `.docx` — via `mammoth`; text-only tables (with footnotes) and chart data become pipe Markdown, and OMML / Office Math equations (Word-native or MathType "Convert to Office Math") are rewritten to inline LaTeX, including footnote and endnote math. Classic MathType OLE objects carry no OMML and are kept only as their preview image. Simple fields (`w:fldSimple`, e.g. caption numbers) keep their displayed result, and directly hidden runs (`w:vanish`) are omitted with a warning, matching what Word displays.
- `.epub` — via `ebooklib` + `markdownify`; keep spine order, then append
  supplemental document items (not the EPUB 3 navigation document) with a
  warning. Resolve images relative to each
  chapter before basename fallbacks, so equal filenames in different chapter
  directories keep their own images. Non-rendered script/style/template content
  is omitted with a warning; interactive `hidden` / `display:none` text is kept.
- `.ipynb` — via `nbconvert`; code-cell output images and Markdown attachments
  use `<output-stem>_files/` with relative Markdown references

Local HTML images resolve against the first `<base href>` (or the source file
URL). HTML and EPUB image lookup uses the decoded URI path; relocated references
retain query strings and fragments. HTML/EPUB link targets encode parentheses
for CommonMark, and DOCX cleanup preserves parenthesis escapes in links and
literal numbered paragraphs such as `5)` and `9)`. Notebook attachment names
with shared prefixes are replaced in a single pass, longest name first.

Pandoc fallback (only if you need these):
- `.doc`, `.odt`, `.rtf`, `.tex`/`.latex`, `.rst`, `.org`, `.typ`
- Relative includes and resources resolve from the source file's directory,
  independent of the Markdown output directory. Successful Pandoc diagnostics
  remain visible on stderr and in the conversion profile; the unified `--json`
  result also includes `warnings` when the profile records any.
- Pandoc extracts embedded and referenced images into `<output-stem>_files/`
  beside the Markdown output and writes relative image references. Nested media
  paths remain distinct in the image manifest; missing resources retain Pandoc's
  diagnostic so they can be restored beside the source and converted again.
- `.odt` uses a temporary copy to expose table header rows, flatten text-box
  paragraphs while retaining inline links, and resolve conditional text from
  its stored `text:is-hidden` state. Diagnostics report these normalizations
  and excluded author-hidden fields; text-box geometry remains in the source.
- `.rtf` normalizes flat field instruction/result containers in a temporary
  copy so Pandoc retains their displayed text and links. Author-hidden text is
  omitted with a warning. Both preparations leave source files unchanged.
- `.typ` evaluates under pandoc, so a real project file that imports its template,
  a package, or a custom function fails there; it then (or without pandoc) keeps the
  source text with `=` headings mapped to Markdown and raw blocks, markup, math, and
  code calls verbatim, recorded as a conversion-profile warning.

## PowerPoint chart and shape transcription (`ppt_to_md.py`)

- uses a chart's own visible title in its `> [Chart]` header, and a picture's alt text (`descr`) as its Markdown alt text
- reads the `mc:Fallback` of other shape-tree `mc:AlternateContent` it cannot interpret (3D models, ink, zoom), so their preview pictures and text are kept; ChartEx stays reported as unsupported
- converts PowerPoint tables to Markdown tables; cell-internal line breaks become `<br>` so they cannot break the pipe-table row structure
- transcribes category charts as category × series tables and scatter/bubble charts as typed X/Y[/size] point tables
- retains parent-to-leaf paths for multilevel categories; date-axis categories
  retain their serial values with the date system and cached/axis format noted
  explicitly. Embedded DOCX charts use this same transcription.
- preserves every readable chart dimension or series and emits `[Chart data warning: <reason>]` for missing caches/count mismatches; `[Chart data unavailable: <reason>]` is reserved for charts with no readable points (and unsupported ChartEx), so XY data is never flattened into a misleading category table
