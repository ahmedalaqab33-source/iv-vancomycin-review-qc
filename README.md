# Clinical Precision Dosing of Intravenous Vancomycin | Review quality checks

Compare two versions of a binary outcome extraction table for an IV vancomycin systematic review.

**Scope.** This repository contains a new, AI-assisted technical companion with invented fixtures. It contains no original study analysis, study dataset, manuscript, results or journal submission materials. Passing these checks does not reproduce or validate a review.

The research question concerns individualized intravenous vancomycin dosing compared with conventional care. Changes to a numerator, denominator or source citation can go unnoticed as a review moves between extractors.

## How to reconcile two extractions

1. Define the outcome, assessment window and arm identifiers before extraction. Use one row per study, arm, endpoint and window.
2. Record a source locator for every observation. Preserve the two versions separately.
3. Compare the snapshots and return every discrepancy to the source report. Document the adjudication independently before synthesis.

Run these commands from a fresh checkout.

~~~sh
python reconcile.py examples/before.csv examples/before.csv
python reconcile.py examples/before.csv examples/after.csv
~~~

The first comparison is clean. The second intentionally reports one event-count change. The exact CSV header is `study,arm,endpoint,window,events,total,source_locator`. All fields are required. Use UTF-8 and nonnegative integer event counts with positive totals.

The first four fields form a unique case-insensitive key. Surrounding spaces are removed. Row order is irrelevant. A changed key appears as removal and addition. Source locators are case sensitive. Messages contain record numbers and field names without the extracted values.

## Limits

Check denominators against endpoint-specific eligibility. A participant count may differ from a measurement count. This tool assumes binary participant outcomes, cannot verify a source document, and never decides which extraction is correct. It does not estimate effects or evaluate a dosing model.

## Installation and tests

Python 3.11 or newer, standard library only. No installation or network access is needed. Run `python -m unittest discover -s tests -v`. Continuous integration runs the tests on Python 3.11 and 3.13. Commands return 0 for clean inputs and a nonzero status for discrepancies or invalid input. Only use non-identifying data locally. Never submit review records in an issue.

## Attribution and reuse

Ahmed Alaqab maintains this technical companion. Codex assisted with implementation and tests. Cite the software separately from any study using [CITATION.cff](CITATION.cff) and the exact Git commit. No rights to research materials are granted. No open-source license has been selected for this tool.
