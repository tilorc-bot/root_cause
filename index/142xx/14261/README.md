# 14261: Deprecate sampling methods in stats module

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#14261](https://github.com/sympy/sympy/issues/14261) |
| **State** | open |
| **Labels** | `stats` |
| **Opened** | 2018-02-18 |
| **Updated** | 2020-04-19 |

## Body

Sampling is a numeric procedure which duplicates what numeric packages (SciPy) already do, and should be out of scope for SymPy. Its implementation in SymPy is incomplete and inefficient, and attempts to fix that divert efforts from other areas of SymPy. 

Specifically, I propose to deprecate

* numsamples parameter of [P](http://docs.sympy.org/dev/modules/stats.html#sympy.stats.P)
* numsamples parameter of [E](http://docs.sympy.org/dev/modules/stats.html#sympy.stats.E)
* numsamples parameter of [density](http://docs.sympy.org/dev/modules/stats.html#sympy.stats.density)
* [sample](http://docs.sympy.org/dev/modules/stats.html#sympy.stats.sample)
* [sample_iter](http://docs.sympy.org/dev/modules/stats.html#sympy.stats.sample_iter)
