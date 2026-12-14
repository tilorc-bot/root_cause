# 15859: pdf method of MarginalDistribution syntactically incorrect

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#15859](https://github.com/sympy/sympy/issues/15859) |
| **State** | open |
| **Labels** | `Could Close`, `Easy to Fix`, `stats` |
| **Opened** | 2019-01-27 |
| **Updated** | 2026-11-13 |

## Body

While cleaning up the code, I realized the following problem. However, as I am not that familiar with the stats module and therefore wasn't able to write a test that covers the potential issues, I open an issue.

Consider the method:
https://github.com/sympy/sympy/blob/d4475aceb1a2591777b82818d90ce1d09204ab36/sympy/stats/joint_rv.py#L312-L328

The primary issue is
https://github.com/sympy/sympy/blob/d4475aceb1a2591777b82818d90ce1d09204ab36/sympy/stats/joint_rv.py#L327
where `expression` is not defined. Should probably be `expr`. However, looking at 
https://github.com/sympy/sympy/blob/d4475aceb1a2591777b82818d90ce1d09204ab36/sympy/stats/joint_rv.py#L322
it may be that it should instead be `expr.args[0]`.

On
https://github.com/sympy/sympy/blob/d4475aceb1a2591777b82818d90ce1d09204ab36/sympy/stats/joint_rv.py#L314-L315
one may replace `args[1]` with `rvs`

Now, https://github.com/sympy/sympy/blob/d4475aceb1a2591777b82818d90ce1d09204ab36/sympy/stats/joint_rv.py#L315
is redefined by
https://github.com/sympy/sympy/blob/d4475aceb1a2591777b82818d90ce1d09204ab36/sympy/stats/joint_rv.py#L321
and
https://github.com/sympy/sympy/blob/d4475aceb1a2591777b82818d90ce1d09204ab36/sympy/stats/joint_rv.py#L326
and, hence, it should probably be moved to an `else:` clause just before
https://github.com/sympy/sympy/blob/d4475aceb1a2591777b82818d90ce1d09204ab36/sympy/stats/joint_rv.py#L328

First, though, it would be good to make sure that this code is covered by a few tests since there are many things that are not obvious when just browsing the code. For example, the arguments to `pdf` are redefined on line
https://github.com/sympy/sympy/blob/d4475aceb1a2591777b82818d90ce1d09204ab36/sympy/stats/joint_rv.py#L325
which may be OK or just an unfortunate variable naming.
