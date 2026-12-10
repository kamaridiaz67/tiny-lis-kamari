# Strategy — "Tiny LIS: Shortest Python Subsequence Solver Wins"

## Bounty (verified from https://make.fun/api/competitions, 2026-12-11)

- Slug: `u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817`
- Prize: $2.00 USDC, free entry, top 10 smallest passing Python solutions share it ($0.62 down to $0.03). Deadline 2026-12-16T00:00Z.
- 3,139 submissions already at check time; several passing entries claim 194–260 bytes, so a top-10 place is a long shot — the goal is a correct, passing entry, not a guaranteed win.
- Gate before golf: an entry must pass **every** hidden case; one failure ranks below all passing entries and takes no prize.
- Ranking: compressed size (PAQ-style context-mixing model with a ~27 KB primer of common English/Python text), not raw byte count. A packed/base64 payload looks near-random to the model (~8 bits/byte) plus a decoder stub, so plain idiomatic code wins. Every extra file in the repo adds its path + content to the weighed stream, so the repo is kept minimal: `main.py`, `README.md`, `LICENSE`, `STRATEGY.md` only.
- Harness: program/v1, sandbox, no network, run once per test case, executed twice — the two runs must write identical bytes. A crash or timeout loses that case alone.

## Correctness first

- **Algorithm:** patience sorting, O(N log N). `tails[k]` = smallest possible tail of a strictly increasing subsequence of length k+1. This is the only shape that survives the hidden N = 50,000 cases under the 4 s wall cap; O(N²) DP and a linear tail scan per element are dead on arrival.
- **Strictly increasing:** `bisect_left`, not `bisect_right`. Equal values replace a tail instead of extending it, so `7 7 7 7 7` gives LIS 1, not 5. This is the single most likely hidden-case trap, and it is covered by the public sample (case 2) and by dedicated tests.
- **Parsing:** one `read().split()` + `map(int, …)` over the whole input — fast enough for T = 50 × N = 50,000 (2.5 M integers) and immune to line-break variations (a case's N numbers may wrap lines).
- **Deterministic output:** pure function of the input, no randomness, no time, no dict-order dependence — the two harness runs write identical bytes.

## I/O — the other trap

The brief says the program reads `/input/<id>.in` and writes `/output/<id>.out`. The program/v1 harness mounts only that case's input file under `/input` and does **not** read stdout (stdin is closed in grading), so a stdin-only program would write nothing and fail every case. `main.py` therefore:

1. globs `/input/*.in` (the only file there) and reads it, and
2. writes the answers to `/output/<same stem>.out`, creating `/output` if needed.

A stdin/stdout fallback is kept only so the public sample can be checked locally with a pipe; it is never taken in grading because `/input/*.in` always exists there.

## Size (golf) — second revision

- Revision 1: readable version with docstring and named function.
- Revision 2: golfed version of the same logic — aliased `bisect_left`, `glob` import, single-letter locals, `f[0][7:-3]` for the output stem instead of `os.path.basename`, slice-free output write. Same behaviour, same tests, fewer bytes.
- Deliberately **not** packed, base64'd, or self-extracting: the compressed-size model charges packed payloads at ~8 bits/byte, so that would lose, not win. Plain predictable spellings are kept because the primer rewards them.

## Tests run locally (see test log in the final report)

- Public sample (file mode and pipe mode): `3, 1, 5` — exact match.
- 300 random cases (N ≤ 12, values −5..9) vs an O(N²) brute-force DP reference: all match.
- Edge cases: all equal, strictly decreasing, strictly increasing, single element, negatives, INT32 extremes, N = 1, T = 50.
- Performance: one N = 50,000 random case and one N = 50,000 increasing case — both well under the 4 s cap.
