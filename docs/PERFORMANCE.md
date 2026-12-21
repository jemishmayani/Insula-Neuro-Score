# Performance (4× CPU throttling, 412×915, 3 runs)

| Measure | Median | Worst | Budget |
|---|---|---|---|
| cold start (Home ready) | 309 ms | 343 ms | 2500 ms |
| tab navigation | 19 ms | 21 ms | 200 ms |
| search keystroke | 10 ms | 11 ms | 60 ms |
| calculation update | 22 ms | 22 ms | 50 ms |
| Guide open (first) | 78 ms | 80 ms | 900 ms |
| Guide open (repeat) | 28 ms | 30 ms | 350 ms |
| Home render | 17 ms | 18 ms | 200 ms |
| Drugs list open (first) | 86 ms | 103 ms | 1500 ms |
| drug page open | 49 ms | 54 ms | 900 ms |
| search keystroke (all content loaded) | 8 ms | 9 ms | 100 ms |

Measured on GitHub Actions (tests.yml, perf job) on 21 Dec 2026 at commit 60b1759: v0.31.0 content with 104 scores, 252 drugs, 124 consent procedures and 147 exam topics. The perf job reruns this on every push and shows the table on the run page; `python3 tests/perf.test.py` rewrites this file locally.
