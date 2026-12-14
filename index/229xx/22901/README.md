# 22901: CSE shouldn't treat matrix element as an atom

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#22901](https://github.com/sympy/sympy/issues/22901) |
| **State** | open |
| **Labels** | `simplify` |
| **Opened** | 2022-01-22 |
| **Updated** | 2022-01-23 |

## Body

After recent PR #22840 which improved CSE behavior to avoid unnecessary substitution of matrix symbols, @asmeurer had a [suggestion](https://github.com/sympy/sympy/issues/22840#issuecomment-1012531049_) that not treating matrix element as an atom would keep that behavior while still allowing cse to process potentially common index expressions

I'll submit a PR shortly to make the change


