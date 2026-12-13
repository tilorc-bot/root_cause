# root_cause

A log of issues that turn out to share a root cause: full duplicates, and
partial ones where a single example in a multi-example issue matches another
issue.

Each entry records what the shared cause is, how the link was checked, and
what was left unchecked, so the claim can be re-verified later instead of
taken on trust.

## Entries

| # | Issues | Shared root cause | Relation | Status |
| --- | --- | --- | --- | --- |
| [0001](dupes/0001-eval-interval-pole-inside-function-argument.md) | [sympy#30319](https://github.com/sympy/sympy/issues/30319) (example 4), [sympy#31760](https://github.com/sympy/sympy/issues/31760) | `Expr._eval_interval` misses a jump in the antiderivative when the pole is inside a function's argument | Partial | Reproduced; fix untested on example 4 |

## Adding an entry

Copy [`dupes/TEMPLATE.md`](dupes/TEMPLATE.md) to `dupes/NNNN-short-slug.md`
with the next free number, fill it in, and add a row to the table above.

Field values:

- **Relation**: `Full` (the issues report the same bug) or `Partial` (only
  part of one issue, such as one example, shares the cause).
- **Status**: how far the claim was checked, for example `Read only`,
  `Reproduced`, or `Confirmed by fix`. Say what is still open.
