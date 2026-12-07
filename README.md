# PRIME VOIDS PREDICTIONS — what a search for dense prime clusters should find up to 10^18, written down in advance

**What this is.** A computer search is looking for windows of 24 numbers of a fixed pattern, at least 18 of them prime, up to 10^18. This repository holds predictions of what it will find in quadrillions 67 to 1000 (from 6.6·10^16 to 10^18), fixed on 7 December 2026, before the search reached those numbers. They cover the number of such clusters, the first window with 19 primes, the split between the two kinds of window ("pink" and "cyan") and the way the primes divide over the three cells of a window. The counts come from the Hardy–Littlewood prime k-tuples conjecture. Two ideas from the project are tested as well: that the pink–cyan balance stays near zero, and that a tie is followed by a pair. The rules of the check and the program that applies them are included. The search program and the list of clusters found so far are not.

**Author.** Pavlo Kulyk, independent researcher. The spiral the windows come from, and the idea that the colour balance stays near zero, are the author's.

**Version.** Not released yet; no DOI. The predictions date from 7 December 2026 (Kyiv time).

## The windows

Take a number x and the 24 numbers x + 2730·j + 546·i + d, with j = 0, 1, 2 (three cells), i = 0…3 and d = 0 or 10. "Pink" windows have x ≡ 841 (mod 2730), "cyan" ones x ≡ 241 (mod 2730). At most 23 of the 24 numbers can be prime, because one is always divisible by 11. A *cluster* is a window with at least 18 primes. The first one starts at x = 5701 (cyan). A cluster belongs to quadrillion N if its last number, x + 7108, lies in ((N−1)·10^15, N·10^15].

## What was known when this was written

- The search had finished quadrillions 1–57: 29 clusters (15 pink, 14 cyan), none with 19 primes.
- ChatGPT had searched up to 65.3·10^15 and listed one more cluster, a pink one in quadrillion 61.
- The search was working on quadrillion 58 when the predictions were fixed, and on quadrillion 59 when this repository was prepared. That is why only quadrillions 67–1000 count.

## The predictions (quadrillions 67–1000)

| What | Prediction | Counts as a miss |
|---|---|---|
| Clusters (18 or more primes of 24) | 105 | fewer than 88 or more than 122 |
| Windows with 19 or more | 3.1 on average; at least one with probability 95 % | none found |
| First window with 19 or more | even chance by the end of quadrillion 186 | not scored |
| Windows with 20 or more | at least one with probability 6.6 % | not scored |
| Pink and cyan | equal; for 105 clusters normally 44 to 61 of each | a split this uneven has probability below 5 % |

**Primes per cell.** For clusters of exactly 18, the same in both colours: 5+6+7 57 %, 6+6+6 18 %, 4+7+7 9 %, 4+6+8 8 %, 5+5+8 7 %, 3+7+8 1 %. So far 14 of 15 pink and 8 of 14 cyan clusters were 5+6+7; if that difference is chance, it should fade.

**The author's idea: the balance stays near zero.** Count pink minus cyan over the new clusters only, starting from 0, and take the highest minus the lowest point. With random colours this range is typically about 14 for 100 clusters. The idea is supported if the range is so narrow that random colours would give it at most 5 % of the time (8 or less for 100 clusters).

**The rule "after a tie comes a pair".** After a quadrillion that levels the score, the next quadrillion with clusters should hold both colours. The rule says always; chance says about 4 % of the time. One exception is enough to reject the rule in this form.

Even if the theory is right, the cluster count misses its interval about one time in ten, and no window with 19 primes turns up about one time in twenty.

## The outcome (quadrillions 67–1000, search finished on 7 December 2026)

| What | Found | Verdict |
|---|---|---|
| Clusters (18 or more primes of 24) | 124 against 105 predicted | **missed**: 2 above the upper limit of 122 |
| Windows with 19 or more | 2: one with 19 primes (quadrillion 235), one with 20 (quadrillion 512) | **came true** |
| Pink and cyan | 58 and 66; a split this uneven or more has probability 53 % | **came true** |
| The balance stays near zero | range 21; random colours give one this narrow 83 % of the time | **not supported** |
| After a tie comes a pair | 0 of 5 | **failed** |

If the theory is right, 124 or more clusters turn up 3.8 % of the time. As stated in advance (see above), one such miss does not refute it.

## What is in this repository

| File | What it is |
|---|---|
| `docs/predictions_2026-12-07_uk.md` | The predictions and the rules of the check, in Ukrainian. This is the original text. |
| `data/predictions_2026-12-07.json` | The same numbers for the program. |
| `results/hl/hl_expected_by_quadrillion.csv` | 1,000 rows: the expected number of windows in each quadrillion. |
| `scripts/predictions.py` | The check: compares search results with the predictions. |
| `docs/results_2026-12-07_uk.md` | Interim outcome on 7 December 2026, with quadrillions 67–796 searched, in Ukrainian: 108 clusters, the first windows with 19 and with 20 primes, and a later forecast for 21 or more. |
| `docs/results_final_2026-12-07_uk.md` | Final outcome, with quadrillions 67–1000 all searched, in Ukrainian. |
| `.zenodo.json`, `CITATION.cff`, `LICENSE`, `LICENSE-CODE` | Citation metadata and licences. |

The first four files will not be changed. Results will be added as new files. The CSV file is UTF-8 with BOM, comma-separated, with a header row.

## What is not in the dataset, and why

The search program, the program that computed the forecast, the list of clusters and the conversations behind the project are in a private working repository for now. The Ukrainian text mentions one script from there, `oracle/pull_results.sh`.

## How to check a number yourself

Add up the column `at_least_18` in `results/hl/hl_expected_by_quadrillion.csv` for quadrillions 67 to 1000: the sum is 105.0. The same for `at_least_19` gives 3.09, and 1 − e^(−3.09) = 95 %.

The check needs Python 3 with `numpy` and the search output, which will be added later:

```bash
python3 scripts/predictions.py check results/search
```

## Things to know before analysing

- **The forecast rests on an unproved conjecture.** It is the Hardy–Littlewood prime k-tuples conjecture, evaluated numerically: for each set of k positions, the expected count is a constant that depends on the set, times the integral of 1/(log t)^k. Inclusion–exclusion turns this into windows with exactly k primes.
- **The intervals** treat clusters as independent random events (a Poisson distribution) and the colours as a fair coin.
- **The date.** A commit date can be set by hand. The time GitHub received the files is on the repository's [activity page](https://github.com/pavlo-kulyk/prime-voids-predictions/activity).

## Data dictionary

`results/hl/hl_expected_by_quadrillion.csv`, every column filled in all 1,000 rows:

| Column | Meaning |
|---|---|
| `quadrillion` | N, from 1 to 1000. |
| `exact_16` … `exact_24` | Expected windows with exactly that many primes, both colours together. |
| `at_least_18`, `at_least_19` | Expected windows with at least 18 or 19 primes. |

## Licence

- Data and texts (`data/`, `docs/`, `results/`): [Creative Commons Attribution 4.0 International](LICENSE) (CC BY 4.0).
- Code (`scripts/`): [MIT](LICENSE-CODE).

## Use of AI tools

The windows came out of the author's conversations with ChatGPT (OpenAI). Claude (Anthropic) wrote the forecast, the rules of the check, the program and this documentation at the author's request. The author is responsible for the publication.

## How to cite

Kulyk, P. (2026). *PRIME VOIDS PREDICTIONS: expected prime clusters of at least 18 among 24 numbers between 6.6·10^16 and 10^18, fixed on 7 December 2026* [Data set]. GitHub. https://github.com/pavlo-kulyk/prime-voids-predictions

Machine-readable metadata is in `CITATION.cff`.

## Versions

| Version | Date | DOI | Changes |
|---|---|---|---|
| — | 7 December 2026 | — | Predictions published; no release yet. |
| — | 7 December 2026 | — | Interim outcome added (quadrillions 67–796); the predictions are unchanged. |
| — | 7 December 2026 | — | Final outcome added (quadrillions 67–1000); the predictions are unchanged. |
