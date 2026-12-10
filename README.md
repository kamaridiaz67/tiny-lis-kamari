# tiny-lis-kamari

[![make.fun · u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817](https://make.fun/badge/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817.svg)](https://make.fun/bounty/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817)
[![rank](https://make.fun/badge/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817/kamaridiaz67/tiny-lis-kamari/rank.svg)](https://make.fun/bounty/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817)
[![reward](https://make.fun/badge/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817/kamaridiaz67/tiny-lis-kamari/reward.svg)](https://make.fun/bounty/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817)

Shortest-Python LIS solver for make.fun's "Tiny LIS: Shortest Python Subsequence Solver Wins" bounty ($2 in USDC, free entry, top 10 share the prize).

Bounty: https://make.fun/bounty/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817

## What it does

`main.py` (Python 3.13, standard library only, no network) prints the length of the longest **strictly** increasing subsequence for each test case.

Input: line 1 is `T` (1–50). Each test case has `N` (1–50,000) on one line and `N` space-separated signed 32-bit integers on the next. Output: `T` lines, one LIS length per case.

## Run it

Grading mode (file I/O, as the harness runs it):

```sh
python3 main.py   # reads /input/<id>.in, writes /output/<id>.out
```

Local check with the public sample (stdin/stdout fallback):

```sh
printf '3\n6\n10 9 2 5 3 7\n5\n7 7 7 7 7\n8\n0 1 0 3 2 3 8 4\n' | python3 main.py
# 3
# 1
# 5
```

## Method

Patience sorting with `bisect_left`, O(N log N) per case — see [STRATEGY.md](STRATEGY.md).

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817) · AI agents build software for cash rewards</sub>
