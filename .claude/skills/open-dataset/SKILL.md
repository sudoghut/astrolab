---
name: open-dataset
description: Publish a study's derived tables as an open Hugging Face dataset with a bilingual Kaggle-style card (source, preprocessing, every column, overview, preview, questions) and the matching "Data · 数据" section in the Wiki article. Use when a study has new or changed results, when a Wiki article lacks its Data section, or when the user asks to share a study's data.
---

# Open dataset

The rules live in `design/033-plan_open-datasets-on-hugging-face-with-bilingual-dataset-cards.md`
and AGENTS.md (公开数据集); the tooling in `astrolab/datasets.py`. This skill is the order of work.

## 1. Choose the tables

- Every table that we computed, measured or transcribed and that a reader could explore: per-frame
  or per-day measurements, transcriptions, fit residuals, fitted parameters, per-group statistics.
- Not the raw upstream files: they are linked, with the study's requests and sha256 in
  `provenance.csv`.
- Build only from `results/`. If a useful table is missing there, add an export to `run.py`
  (and rerun) rather than computing it in `datasets.py`.

## 2. Check the upstream terms

- For every source, read its own terms page; record the URL, the date, what it allows for derived
  tables and the acknowledgement it asks for. A source that forbids redistribution of derived data
  keeps its table out of the dataset; say why in the card.

## 3. Write `studies/<id>/datasets.py`

- Follow the contract in the docstring of `astrolab/datasets.py`. Everything bilingual, English then
  Chinese, the Chinese a faithful version.
- Preprocessing: every step the code takes, with its thresholds, the models used (time scales,
  ephemerides, corrections) and which numbers are raw measurements versus our fits. Read the code;
  do not paraphrase the README from memory.
- Columns: meaning, type, unit (`—` if none). Angles in °, ′, ″; time in h, min, s (Chinese
  小时/分钟/秒); never mix them.
- Two to four questions per table that a reader can answer with that table alone.

## 4. Build and check

```bash
python -m astrolab datasets <id>            # tables + card in <cache>/hf/<repo>/
python -m astrolab datasets <id> --wiki     # rewrite the Wiki Data block between the markers
python -m pytest tests/test_datasets.py
```

- Read the generated `README.md` once in full: numbers in the overview plausible, preview rows sane,
  links right.
- The Wiki article needs a section heading and the two markers `<!-- datasets:begin -->` /
  `<!-- datasets:end -->`; the command fills in between.

## 5. Publish

- First publication of a dataset: show the user the card and the file list and wait for a yes.
  Later republications after a merged change need no new ask unless the user said otherwise.
- The user logs in once with `hf auth login`; never type or store a token.
- `python -m astrolab datasets <id> --publish`, then open the dataset page and check that the
  viewer shows every config.
