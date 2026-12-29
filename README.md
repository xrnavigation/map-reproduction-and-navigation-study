# map-reproduction-and-navigation-study

These are the map files for the map reproduction and navigation study.

## Quick Run

Run everything (create venv, install dependencies, run analysis):

```bash
./run_analysis.sh
```

Output file:

- `map_similarity_results.xlsx` (two sheets: `blind`, `sighted`)

## Manual Run

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python audiom_map_similarity_analysis.py
```

## Review map inputs before scoring

Run `python -m map_similarity.audit` from the repository root with the analysis
dependencies installed. It checks Maps 2 and 3 against the assignments in
`Analysis/`, including participants whose folders are absent. It reports
missing or unexpected files, filename mismatches, geometry and label issues,
and content that suggests a different map. Duplicate checks compare normalized
labels and exact geometry, ignoring grid points, feature order and editor metadata.
A baseline match can be legitimate. Verify flagged maps against their photos.
The command prints findings without changing inputs, scores or workbooks.
