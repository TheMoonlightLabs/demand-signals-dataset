# Demand Signals Dataset — SKILL.md

## Purpose
Use this dataset before writing code to verify that a feature wedge solves a real, primary-sourced external user pain point and passes a 30-second deterministic acceptance test.

## Quickstart (30 Seconds)
1. Fetch `data/signals.jsonl` (one JSON object per line):
   - Fields: `id`, `title`, `platform`, `primary_url`, `comment_count`, `observed_pain`, `incumbent_gap`, `wedge_spec`, `status`, `converted_artifact`.
2. Pick an open signal (`status == "open"`) or run the matching acceptance fixture in `fixtures/` against your live Worker/CLI.
3. Validate locally: `python3 -m unittest test_validate.py`.
