# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Commands

Python 3.10+ (developed on 3.12). Standard library only: do not add dependencies. On the development machine only `python3` is on PATH (`python` is not found), so the commands below use `python3`.

```bash
# Run the analysis (the date is required; the program never reads the system clock)
python3 run.py data/sample.csv --date 2026-12-08 [--out output]

# Run the whole test suite
python3 -m unittest discover -s tests -v

# Run one test module
python3 -m unittest discover -s tests -p test_rules.py -v

# Run one test method (-k filters by name substring)
python3 -m unittest discover -s tests -p test_rules.py -k t01 -v
```

There is no linter, formatter, or build step configured.

## Working process

- `AGENTS.md` sets the workflow: one backlog ticket (GC-01 to GC-06, see `docs/backlog.md`) at a time. Restate the need, list the files to change and the tests to add, and wait for validation before editing.
- Read `docs/rules.md` before touching rule logic. It is the source of truth for GC-R01 to GC-R05. Its tables are still blank: before writing rule code, the team must answer four questions there. Is the threshold inclusive? Which date is the reference? Can anomalies stack? What does a non-numeric value produce? Do not guess these; ask.
- Do not modify anything in `data/` (the reference dataset and oracle). Do not change an existing test to make it pass; fix the code.

## Conventions

- Python standard library only.
- The analysis date is always a parameter, never the system clock.
- A product keeps its `product_id` from input to export.
- Anomalies accumulate; no anomaly overwrites another.
- Business rules: see `docs/rules.md` (GC-R01 to GC-R05).

## Data

Input contract (`README.md`): eight required columns, `product_id` (format `ECO-XXX-0000`, unique), `product_name`, `certification` (may be empty), `cert_expiry` (ISO date or empty), `composition_total_pct` (0 to 110; target 100 ± 0.5), `recycled_claim_pct` (0 to 100), `recycled_documented_pct` (0 to 100, empty if absent), `evidence_url` (may be empty).

- `data/sample.csv` (8 products) is for building and testing rules. Do not change it.
- `data/products_1000.csv` is the raw export from the CSR team: 1,000 rows, four extra columns (`category`, `supplier`, `claim_text`, `updated_at`), and it must be cleaned before analysis. Cleaning fixes spelling and format only and never invents a value. A value that cannot be interpreted stays a GC-R05 anomaly. The cleaned file goes to `data/products_clean.csv`, with one documented rule per correction.

Prohibitions:
- No final decision is delegated to an LLM. Rule outcomes come from deterministic code and the documented rules.
- No personal data in the repo, fixtures, outputs or examples.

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

Output (`README.md` has the full example): each anomaly is `{product_id, rule_code, severity, status, message, observed_value, expected_value, analysis_date}`. `run.py` writes `output/report.html` and `output/report.csv`. The CSV has columns `product_id, product_name, status, rule_code, message`, one row per anomaly; a product with no anomaly gets one row with an empty `rule_code`.

## Tests and the oracle

- `tests/test_oracle.py` runs the full pipeline on `data/sample.csv` and compares each product's status and rule codes to `data/expected.csv`. This is the reference result, and it fails until the rules are implemented.
- `tests/test_rules.py` holds unit tests for individual rules (T01 to T08). Each test's expected value must be written by hand from `docs/rules.md`, not derived from the implementation. Many are still TODOs.
- `tests/_path.py` adds `src/` to `sys.path`. Each test module imports it first, so run tests from the repo root or from `tests/`.

## Current state

This is a snapshot; the ticket list lives in `docs/backlog.md`.

- GC-01, GC-02, GC-04: not implemented. `analyze_product` returns no anomalies, so every product comes out OK.
- `docs/rules.md` tables are still blank; the team fills them in before GC-02.
- The oracle and T01 fail by design until GC-02 is done.
- Commits that close a backlog ticket include `fixes #<issue number>`, which closes the matching GitHub issue.
