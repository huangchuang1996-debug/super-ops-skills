# Workflow composition

These are **templates and phase maps**, not company-specific scripts.

## Args contract (any Workflow JS you generate at runtime)

```js
// args must be provided by the caller — never default to a real company
// args = {
//   target: string,              // required
//   modules_resolved: string[],// required — expanded ids, not preset strings alone
//   outputDir: string,           // required
//   depth: 'quick'|'standard'|'max',
//   collectors: object,          // from detect_collectors.py
//   browserSessionPrefix: string // unique per run
// }
```

## When to use Workflow tool vs inline agents

| Situation | Approach |
|-----------|----------|
| One module (e.g. ads only) | Inline agents following SKILL.md |
| Full / multi-module in-depth | Dynamic Workflow: parallel gather → analyze → verify → playbook |
| User said "use a workflow" / ultracode | Workflow tool |

## Phase map (full run)

1. **Init** — detect collectors, init_run.py (expand presets), write RUN-CONFIG  
2. **EntityLock** — COMPANY-LOCK only; stop if ambiguous  
3. **Gather** — `parallel` over gather_modules; each returns completeness_contract  
4. **Scorecard fan-in** — orchestrator-only rollup; validate_run.py post_gather (fail closed)  
5. **Analyze** — parallel analysis files supported by evidence (scoped map)  
6. **Verify** — adversarial + claim audit  
7. **Playbook** — pipeline chapters if enabled  
8. **Index** — README, SOURCE-INDEX, validate_run final, finalize RUN-CONFIG  

At most one browser-using agent per run unless separate confirmed sessions. Omit browser tools if enrich not confirmed.

## Modular gather

See `modular-gather.md` for per-module task blurb patterns.

## Generating JS at runtime

If you emit Workflow JS:

- Use `args.target`, `args.modules`, `args.outputDir` only  
- Ban string literals of demo companies as targets  
- Include Completeness Contract instructions in every gather prompt  
- Browser: only if `args.collectors.browser_enrich_possible` and module needs it  
