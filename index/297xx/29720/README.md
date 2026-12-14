# 29720: stats/frv.py: a line of self that does nothing in the code

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#29720](https://github.com/sympy/sympy/issues/29720) |
| **State** | open |
| **Labels** | `stats` |
| **Opened** | 2026-04-28 |
| **Updated** | 2026-04-30 |

## Body

There is a `self` line that does nothing after the if statement in `frv.py`.
Unless I am missing something that this is some kind of workaround, this is not normal
https://github.com/sympy/sympy/blob/0788103869a0d33724dc43de69dca8e857aa5c39/sympy/stats/frv.py#L467-L480

This is a similar to the https://github.com/sympy/sympy/pull/29711#event-24879667112
Seems like the tests nor the linter tests cannot detect such cases like this.
