# 23336: expand syntax of symbol create to allow inclusive end

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#23336](https://github.com/sympy/sympy/issues/23336) |
| **State** | open |
| **Labels** | `core` |
| **Opened** | 2022-04-08 |
| **Updated** | 2022-04-14 |

## Body

Numerically indexed variables follow Python slice syntax and are zero based. It might be nice to allow the user to have a way to include the end point.

This can already be done like

    >>> sym = lambda x, a, b: take(numbered_symbols(x, start=a), b - a + 1)
    >>> sym('x', 1, 3)
    [x1, x2, x3]

But since we already do this:

    >>> var('a:c')
    (a, b, c)

Perhaps *this* could be changed

    >>> var('a1:a3')
    (a1a3,)  <---    to give (a1, a2, a3)

Or syntax be modified something like `var('a1:-3')` to do the same?

But considering how complicated interpreting that slice syntax is, maybe this is not a good idea:

    >>> var('x5:9:3')
    (x50, x51, x52, x60, x61, x62, x70, x71, x72, x80, x81, x82)
