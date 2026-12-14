# 11054: Slow down of doit method for symbolic sums

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#11054](https://github.com/sympy/sympy/issues/11054) |
| **State** | open |
| **Labels** | `Performance`, `concrete` |
| **Opened** | 2016-04-27 |
| **Updated** | 2019-03-17 |

## Body

Hi all, I have found another slow down from version 0.7.2 to 1.0.0 still related to the doit method of the unevaluated sums. However, this is not related to the piecewise_fold method. On my machine it takes four times longer to evaluate such expression as the one in the linked file. I link the example that examplify the issue. http://lpsc.in2p3.fr/lyonnet/shared/test_doit2.py. @asmeurer tracked the commit to be 6800beb19babe7caf0f414aa9634b9cd4b374911 most likely

