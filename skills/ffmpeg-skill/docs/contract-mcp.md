# ffmpeg-skill contract detail: MCP relationship and consuming the contract

Detail file for `docs/contract.md`. Open for MCP derivation/translation/annotations/default surface/prompts, planner consumption steps and where code/tests live.

## MCP relationship

`mcp/server.py` is a transport. It holds no tool table and no schema of its own:

```
argparse parser  →  ToolSpec.input_schema  →  contract  →  MCP tools/list inputSchema
```

At start-up the server builds the ToolSpecs (`_contract.build(detect=False)`) and
derives each `tools/list` entry with `_contract.mcp_tool`: the name is the ToolSpec
name, `description` is the ToolSpec's own one-line description (unchanged from the
CLI's `--help` first line), the order is the contract's sorted order, and `inputSchema` is
`_contract.mcp_input_schema(ToolSpec)`. The structured-arguments note that explains how to
call a tool (`_contract.MCP_STRUCTURED_NOTE`) is server-wide, not per-tool: it is sent once,
in `initialize`'s `instructions` field, rather than appended to all 42 descriptions (1.20.0).
`tools/call` maps structured arguments to
argv with the ToolSpec's `mcp.positional` and `mcp.argument_exceptions`. A new
public script, a removed one, or a changed parser therefore changes the MCP surface
with no edit to `mcp/`; `tests/test_contract.py` proves this by copying the skill,
adding, removing and editing scripts, and reading `tools/list` again.

A `tools/call` request can opt in with `params._meta.progressToken` (string or
integer). `notifications/progress` echoes the token and carries a strictly
increasing notification count as `progress`. Its `message` reports the current
FFmpeg step's percent and estimated time remaining when the step knows its
duration, or media seconds processed otherwise. Each step has its own clock, so
the server omits an overall `total`. Updates arrive before the final response,
at most twice a second. Dry runs and calls without a token have no updates.

### Translation, and what JSON Schema cannot say

| ToolSpec.input_schema | MCP inputSchema |
|---|---|
| `properties.<dest>.type / enum / default / description / items` | copied as is |
| `properties.<dest>.cli`, `.common` | dropped (ffmpeg-skill-only keys) |
| `positional` | same properties, passed by name; description gets a `(positional N)` prefix |
| `required` | `required` of the structured branch |
| `mutually_exclusive` groups | `allOf: [{not: {required: [a, b]}} …]` for every pair |
| `one_of_required` groups | `anyOf: [{required: [a]}, …]` |
| raw `argv` compatibility | an `argv` array property; top-level `anyOf: [{required: [argv]}, <structured branch>]` |
| `additionalProperties: false` | kept |

Two things are documented rather than encoded, because JSON Schema has no way to
express them: when `argv` is present every other key is ignored (stated in the `argv`
description), and MCP has no notion of positional order, so positionals are named
properties whose order is only informative. `%(default)s` help interpolation is
already applied when the ToolSpec is built.

The `tools/list` document is deterministic (byte-identical across processes and
identical to the translation of `contract --json`), which the tests check.

No `inputSchema` lists `json` or `progress`: they are transport flags `mcp/server.py` sets
itself -- it appends `--json` for every tool but `look` and `probe` -- rather than arguments a
caller chooses. 1.10.0-1.26 listed them unless `FFMPEG_SKILL_MCP_LEAN=1`; 2.0 leaves them out for
good (see `contract-stability-history.md`, "What 2.0 changed"). A client that still sends either is not refused: the server maps
it like any other key.

### Annotations: read-only means it writes no file

Each `tools/list` entry carries MCP `annotations` (`_contract.mcp_annotations`). `readOnlyHint` is
true for the three tools that write no artifact: `probe`, `check` and `cropdetect`. On the CLI
they still take `--plan FILE` and `--overwrite` like every tool. Over MCP the two property names
stay in their `inputSchema`, with descriptions that say they are refused
or have no effect (`_contract.MCP_READ_ONLY_REFUSED`), and the server runs these three tools
with `FFMPEG_SKILL_READ_ONLY=1`. With that variable set, `--plan` is refused after argparse,
however a raw `argv` spells it (`kind: input`, `error.reason: read_only_plan_refused`), and no
file is written. Every other tool is annotated `destructiveHint: true`: none edits its input,
but with `overwrite` it replaces an existing file at its output or plan path, which MCP does not
count as an additive update. The hints are hints: a client must not treat them as a security
boundary.

### Default `tools/list` surface: core 12, opt-in for all 42

By default `tools/list` returns only the core dozen in `_contract.MCP_CORE_TOOLS` (`render`,
`look`, `caption`, `export`, `check`, `fit`, `cut`, `audio`, `loudness`, `graphics`, `silence`,
`probe`) rather than all 42, so a session doesn't pay context for 30 schemas it is unlikely to ever call
directly -- the set is the tools eval iterations 17-20's ground-truth `expect` lists actually name
most often across the corpus in `evals/agent_prompts*.json`. Every tool -- including the other 30
-- is still callable by name through `tools/call` regardless of what `tools/list` advertised; the
contract (`ffmpeg-skill contract --json`) still describes all 42 unconditionally. Set
`FFMPEG_SKILL_MCP_FULL=1` (anything but "" or `0`) in the server's environment to make `tools/list`
return all 42, as every version before 1.18.3 did.

Set `FFMPEG_SKILL_MCP_TOOLS=probe,cut,fit,export,check` to advertise a named subset.
The server trims whitespace, ignores duplicate names and preserves contract order.
A blank value uses the default list. An unknown name or a nonblank list with no names
returns a `tools/list` error naming the setting. The full-catalogue setting takes
precedence. The same selection applies to `mcp/server.py --list`, which exits 2 for an
invalid selection. `tools/call` and `prompts/list` keep their existing behavior.

### `prompts` capability: five workflow recipes

Roadmap 1.20.0 "agent ergonomics": the server advertises `capabilities.prompts` in `initialize`
and answers `prompts/list` / `prompts/get` with five canned workflows an agent can ask for by
name instead of composing the individual tool calls itself: `reel`, `podcast`, `multicam`,
`delivery_check`, `hdr`. `prompts/list` returns each one's `name`, `description` and `arguments`
(from `_contract.MCP_PROMPTS`); `prompts/get {name, arguments}` fills the matching template and
returns one user-role text message naming the actual command lines to run and what to check
afterward -- the same facts SKILL.md's own request table states, addressed by workflow instead of
by request phrasing. A missing required argument is a JSON-RPC error (`prompts/get` never guesses
a path or a platform); an unknown prompt name is a JSON-RPC error too, distinct from "method not
found" since `prompts/get` itself is a real method.

A line on stdin that is not JSON is answered with a JSON-RPC parse error (`-32700`, `id: null`)
rather than dropped, so a client whose request was mangled does not wait for an answer that
never comes; a JSON value that is not an object, and a notification, still get no response.
An unknown method is `-32601`, any other handler error `-32000`. These are recipes, not new tool calls: every
command line a prompt names is one `tools/call` (or the CLI) can already run.

## Consuming the contract from an agent

A planning agent (for example video-production-agent's SkillRegistry) can:

1. run `ffmpeg-skill contract --json` once and register the skill by `skill.id` and the
   tools by `id`;
2. resolve `capabilities.required` against `capabilities.available` before planning;
3. pick a tool by `role`, `inputs`/`outputs`, `video_required` and `audio_only`;
4. build the call from `input_schema` and the argument mapping, plan with `--dry-run`;
5. run, parse `output_schema`, then run `verification.tools`, adding `look` when
   `requires_visual_verification` is true and the output has a video stream. The flag is
   per tool, not per call: an audio-only `join` and `render --template podcast` write no
   picture, and `look` is skipped for them (`Look: not needed`).

The measurement documents (`probe`, `check`, `scenes`, `sync`) are ffmpeg-skill's own
shapes, not another system's Observation model; convert them in the agent's adapter.
ffmpeg-skill contains no agent-specific code.

## Where things live

- `scripts/_platforms.py`: the delivery table (destinations, specs, safe zones) read by check/export/render/caption/graphics/look
- `templates/*.json`: the shipped delivery templates `render.py --template NAME` fills
- `scripts/_contract.py`: the generator (`--json`, `--static`, `doctor`)
- `bin/install.js`: `ffmpeg-skill contract` and `ffmpeg-skill doctor`
- `tests/test_contract.py`: schema, consistency (scripts = MCP = installer), MCP inputSchema derived from the contract (equality, determinism, drift, round trips), dry-run, JSON shapes, verification policy, real-media run
- `evals/contract/`: questions an agent must answer from the contract alone, with the expected answers checked against the live contract
- `tests/release_check.sh`: runs the contract from the packed and installed copies before a release
