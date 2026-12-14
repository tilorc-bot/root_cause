# 8871: Expand (x+y)**k

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#8871](https://github.com/sympy/sympy/issues/8871) |
| **State** | open |
| **Labels** | `core` |
| **Opened** | 2015-01-22 |
| **Updated** | 2022-05-17 |

## Body

Currently, for any explicit `Integer` `k`, `(x+y)**k` can be properly expanded. However, for a nonnegative integer symbol `k`, this sum is not expanded. It could, easily, using the [binomial theorem](https://en.wikipedia.org/wiki/Binomial_theorem).

This should probably be updated in [`_eval_expand_multinomial`](https://github.com/sympy/sympy/blob/70c4525762b00a58399211a847d36479eebb8107/sympy/core/power.py#L740).

