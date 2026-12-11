# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Commands

Python 3.10+ (developed on 3.12). Standard library only: do not add dependencies.

```bash
# Run the analysis (the date is required; the program never reads the system clock)
python run.py data/sample.csv --date 2026-12-08 [--out output]

# Run the whole test suite
python -m unittest discover -s tests -v

# Run one test module
python -m unittest discover -s tests -p test_rules.py -v

# Run one test method (-k filters by name substring)
python -m unittest discover -s tests -p test_rules.py -k t01 -v
```

There is no linter, formatter, or build step configured.

## Working process

- `AGENTS.md` sets the workflow: one backlog ticket (GC-01 to GC-06, see `docs/backlog.md`) at a time. Restate the need, list the files to change and the tests to add, and wait for validation before editing.
- Read `docs/rules.md` before touching rule logic. It is the source of truth for GC-R01 to GC-R05.
- Do not modify anything in `data/` (the reference dataset and oracle). Do not change an existing test to make it pass; fix the code.

## Architecture

The program is a linear pipeline, wired in `run.py`:

1. **Load** (`src/greencheck/loader.py`): `load_products` reads the CSV with `csv.DictReader` and returns a list of dicts with every value as stripped text. Products are not typed or validated yet. `REQUIRED_COLUMNS` is defined here, and the schema check (GC-01) is still a TODO that must raise `SchemaError`.
2. **Analyze** (`src/greencheck/rules.py`): `analyze(products, analysis_date)` calls `analyze_product` for each product and wraps the result as `{product_id, product_name, status, anomalies}`. Status is `OK` when there are no anomalies, otherwise `REVIEW`. `analyze_product` is the rule engine stub (GC-02). `RULES` maps each rule code to its severity, status, and message.
3. **Report** (`src/greencheck/report.py`): `render_html` writes `output/report.html` and works today. `export_csv` raises `NotImplementedError` until GC-04.

Invariants that cut across the pipeline and the output schema (see `README.md`):
- Every input product appears in the output, in input order, with its `product_id` unchanged. `tests/test_smoke.py` checks this.
- All anomalies for a product are kept. Rules stack; none overwrites another.
- Each non-OK status maps to at least one rule code.
- The analysis date is passed in from the command line and flows down to every rule.

## Tests and the oracle

- `tests/test_oracle.py` runs the full pipeline on `data/sample.csv` and compares each product's status and rule codes to `data/expected.csv`. This is the reference result, and it fails until the rules are implemented.
- `tests/test_rules.py` holds unit tests for individual rules (T01 to T08). Each test's expected value must be written by hand from `docs/rules.md`, not derived from the implementation. Many are still TODOs.
- `tests/_path.py` adds `src/` to `sys.path`. Each test module imports it first, so run tests from the repo root or from `tests/`.

## Current state

- GC-01, GC-02, GC-04: not implemented. `analyze_product` returns no anomalies, so every product comes out OK.
- `docs/rules.md` tables are still blank; the team fills them in before GC-02.
- The oracle and T01 fail by design until GC-02 is done.
