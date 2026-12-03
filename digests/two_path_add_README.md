# Two-path addition

## What this is
An attempt to implement the two-path addition described in Anthropic's
"Tracing the Thoughts of a Large Language Model" (2025): one path estimates
the approximate sum, the other computes the exact last digit.
This is a toy model, not Claude's actual mechanism.

## How to run
`python two_paths_add.py`

## What the asserts check
All pairs from 0 to 99, and argument types.

## What I found

### range() bounds
`range(a, b)` covers `[a, b)`: the upper bound is not included.

### round(x, -1)
`round(x, -1)` rounds to the nearest ten; an exact tie (a number ending in 5)
goes to the even ten: `round(15, -1) == 20`, `round(25, -1) == 20`.

### Rounding precision and carry
The precision of the rough path decides whether the last digit alone can
pick out the sum. Let W be the set of values the true sum can take, given
the two rounded numbers. If |W| ≤ 10, every last digit occurs in W at most
once, and no carry is needed. Otherwise a carry mechanism is required.

Rounding both numbers down to tens gives |W| = 19 (the sum lies in [S, S + 18],
where S is the sum of the rounded numbers), so a carry flag is needed.
Rounding down to fives gives |W| = 9 (the sum lies in [S, S + 8]),
so the last digit is enough.