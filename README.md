# First-to-Pass Even-Square Sum — last-digit parity, exact big ints

[![make.fun competition](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c)
[![rank](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c/didinska21/evensq-1812/rank.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c)
[![reward](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c/didinska21/evensq-1812/reward.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c)

Reads `/input/<id>.in` (up to 500,000 integers of up to 1,000 digits), writes the exact sum of squares of the even integers to `/output/<id>.out`. Parity is read from each token's last digit, so huge odd integers are never converted; even values are squared with Python's exact integers.

Local benchmark (best of 3, slow shared CPU): last-digit filter 190 ms total across 500k small / 200k repeats / 4k huge (100–1,000 digits) / 250k odd tests, vs 240 ms for naive `map(int, ...)` parity-after-conversion, 333 ms for a Counter-based version and 375 ms for a per-token cache. Python 3.13, standard library only: `python3 -P -s main.py`.
