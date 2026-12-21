[![make.fun](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c)
[![rank](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c/longd487/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c/rank.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c)
[![reward](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c/longd487/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c/reward.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c)

# First-to-Pass Even-Square Sum

Entry: https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c

<sub>Entered on make.fun — first entry to pass every hidden test wins.</sub>

## Approach

`main.py` reads the single `/input/<id>.in` file, splits on whitespace, and
sums `x*x` for even integers only. Parity is decided from the last decimal
digit's low bit, so odd integers (up to 1,000 digits) are never parsed;
even integers use Python's exact big integers. The answer is written to
`/output/<id>.out`. All four public examples pass; a 500,000-integer stress
case with 1,000-digit evens runs in ~1.1s.
