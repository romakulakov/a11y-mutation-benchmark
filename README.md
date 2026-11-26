# a11y-mutation-benchmark

Code, seeds, mutation operators, coding records and result tables for the
article *A Mutation-Based Method for Ground-Truth Evaluation of the
Effectiveness of Automated Web Accessibility Tools*.

The benchmark injects known, WCAG-traced accessibility defects (mutants) into
four verified-accessible seed applications. It then scans every mutant with
five pinned tools and measures differential detection under strict and
lenient regimes.

## Layout

```
operators/    operators.yaml (36 operators, 7 classes), mutate.mjs,
              generate_mutants.mjs, sites.yaml, transforms/, patches/
seeds/        four static seed apps (dist/), warrant + clean-run dispositions
              (manifest.yaml)
audits/       WCAG-EM-structured self-audit per seed
anchoring/    anchoring.csv (operator -> W3C failure technique / APG clause),
              rubric.md (one decision question per operator, with changelog),
              coding.csv (per-mutant decision and basis)
mutants/      manifest.yaml (118 generated mutants, diff sha256)
harness/      Playwright runners for axe-core, Lighthouse, IBM Equal Access,
              Pa11y, QualWeb + interaction staging + orchestrator
rule-sc-map/  rule -> WCAG SC maps for tools that do not embed SC metadata
analysis/     baselines -> recall (Wilson CIs) -> detectability map
results/      tables/ (computed results used in the article) and the native
              report files written by accessibility-checker during the run
VERSIONS.md   pinned tool matrix of the recorded run
```

## Reproduce

Requirements: Node 20.18.0, Python 3.10+, Chromium via Playwright.

```
npm install
pip install -r analysis/requirements.txt
npx playwright install chromium

node operators/generate_mutants.mjs          # mutants/<id>/ (sha256 vs manifest)
node harness/run_all.mjs --targets seeds   --out results/raw/clean
node harness/run_all.mjs --targets mutants --out results/raw/mutants

python analysis/sync_coding.py               # coding.csv decisions -> manifest
python analysis/compute_baselines.py
python analysis/compute_recall.py
python analysis/build_map.py                 # -> results/tables/*.csv
```

The `scan:*` npm scripts set `NODE_EXTRA_CA_CERTS` for a macOS keychain
export (`npm run cas`). Elsewhere, call `harness/run_all.mjs` directly as
shown above.

## Data notes

- `results/tables/` contains the computed tables reported in the article
  (Tables 2–3, false-positive density, per-mutant detection).
- The normalized per-scan JSON (`results/raw/`) and the generated mutant
  directories are not versioned. Mutants are regenerated deterministically
  from the seeds and `operators/`. Raw scans are reproduced by re-running the
  harness at the versions in `VERSIONS.md`.
- Results are indexed to the pinned tool versions and default configurations.
