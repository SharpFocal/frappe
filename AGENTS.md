# Agent instructions

This is a **personal fork** of [frappe/frappe](https://github.com/frappe/frappe), tracked at `origin = https://github.com/SharpFocal/frappe.git`. The `develop` branch follows upstream `develop` (its merge commits are in the log), with the owner's custom changes and fixes on top. Work on `develop`. Do not open pull requests against upstream `frappe/frappe` unless asked.

## Code index (graphify)

A prebuilt knowledge graph of this codebase lives in `graphify-out/` (`graph.json`, `GRAPH_REPORT.md`, `graph.html`). It is **untracked** — never commit it.

- For any code-research question ("how does X work", "what calls Y", "trace the flow through Z"), query the graph before grepping: invoke the `graphify` skill, then `graphify query "<question>"`. It maps ~52k nodes / ~110k edges across Python and JS with community detection.
- After you change code, refresh the index before finishing: `graphify update .` (incremental re-extract of changed files, no API cost).

## What this is

Frappe is a web framework: Python backend, JavaScript desk UI, MariaDB or Postgres. ERPNext, HRMS, CRM and other apps are built on it, so every change here affects them. Python `>=3.14,<3.15`, Node `>=24` (see `pyproject.toml`, `package.json`).

- Studio: editor (Vue app at `studio/frontend/`) + Python package at `frappe/studio/`. Read `studio/AGENTS.md` before changing either.
- Flow: the agent harness at `flow/` (Python `flow/harness/`, Vue UI `flow/frontend/`).
- UI component library at `ui/` — read `ui/CLAUDE.md` / `ui/CONTEXT.md` before changing it.
- Building/editing a Studio app or page: read `skills/studio-app-building/SKILL.md`.
- Print formats: read `skills/print-formats/SKILL.md`.
- `code_review.md` is the review checklist — check your diff against it before finishing.

## Before you write code

1. Confirm the problem still exists on latest `develop`. Run `git log -p` on the lines involved, and `git log -S '<expression>'` to find the commit that caused it. The code may be fixed already, dead, replaced, or different from the report. If the bug no longer happens, stop and say so.
2. Reproduce it on a site, as a normal user, with the steps from the report. If you have no bench, say so. Never write that you reproduced, tested or checked something you did not run.
3. Read the whole flow before you change either end: the JS caller, the whitelisted method, the controller and its hooks. A wrong value on the server usually comes from the client, and vice versa. Find where the bad value is produced.
4. Look for what already exists. Grep `frappe.utils`, `frappe.ui`, `frappe.model`, the desk components and the CSS for a helper, control, class, field or setting that already does the job. Grep every function, CSS class, token and icon name you use before you use it. Never guess a name.
5. Use `frappe.read_doc` instead of `frappe.get_doc` when permissions need to be checked.

## Making the change

- Fix the cause, where the bad value is produced. Do not add a `try/except`, an `isinstance` check, an `if x:` guard or an `!important` where the error shows up. If you cannot reach the cause, say so.
- Grep the buggy expression across the repo and fix every copy: JS and Python, DocField and Custom Field, form, list, report and print, every caller of the function you change.
- Existing sites already have the bad data. When the bug wrote wrong rows or left orphan rows, add a patch to `patches.txt` that cleans them up.
- Before you remove a guard, override or fallback, read the commit that added it and prove every case it handled is gone.
- Grep the tests that call the function you changed. Update them in the same change. Never weaken a test to make your change pass, unless the old behaviour is the bug.
- Before you change a public function, whitelisted method, hook or JS API, grep its callers in frappe, erpnext and hrms. Add new arguments last, with a default. Never flip a default.
- Smallest correct diff. No reformatting, renames or moves in code you did not need to touch. One fix per commit. Delete what your change leaves unused.
- No comments that narrate the code, the bug or your change. Keep a short comment only for a non-obvious workaround.
- Business logic and validation on the server. Change DocType JSON through the UI, never by hand. Every user-facing string goes through `_()` or `__()`. Validation errors use `frappe.throw(msg, title=_(...))`.
- Desk UI: `frappe.utils.icon()`, `es-button`, `es-badge`, `var(--*)` tokens instead of literal values, gray accents, no inline styles, no `!important`.

## Tests & lint

- `pre-commit run --files <changed files>` (ruff import sort + lint + format, prettier, eslint, commitlint on commit-msg). `pre-commit` excludes `studio/` and `flow/` from JS hooks.
- `bench --site <site> run-tests --module <module>` for the code you touched. This checkout has **no bench and no sites**, so this is not runnable here; say so rather than claiming a run.
- Run tests as a normal user, not Administrator, with `example.com` data. Do not mock the function that decides the result.
- New features come with a test that fails without the change. A bug fix gets one only when the fix is not obvious from the diff. Presentation-only changes ship with a before/after screenshot instead.

## Commits

- Conventional Commits, enforced by commitlint: `fix:`, `feat:`, `refactor:`, `perf:`, `chore:`, and `!` for a breaking change.
- Read the final diff line by line: no debug code, no unrelated files, no comment lines that narrate the change.

## Never

- Claim you ran, reproduced or tested something you did not.
- Add a field, flag, setting or endpoint when an existing one already does the job.
- Put ERPNext, CRM or Drive logic inside the framework.
- Use `ignore_permissions=True` or a blanket role grant to fix a workflow.
- Commit inside document events.
- Add work to every request or desk boot for a rare case.
- Refactor across the repo unless asked.
