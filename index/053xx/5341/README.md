# 5341: A general way to describe and test for singularities is needed

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#5341](https://github.com/sympy/sympy/issues/5341) |
| **State** | open |
| **Labels** | `Bug`, `functions`, `imported` |
| **Opened** | 2011-03-28 |
| **Updated** | 2021-11-19 |

## Body

A few issues require more convenient ways to test function for singularities. issue #5299 limit sin(oo) ) issue #5196 the vakue of sin(oo) issue #4004 series issue #4215 integral on the segment with singular issue #4157 Classifying formulas

Formally, now in Sympy the `oo` has a singularity behavior in SymPy now,
And somehow is used for this aims.


Also things offered about Singularity class that allow to transit of `oo` through e.g. `sin()` function (with morphing of infinite discontinuity Singularity to "interval" Singularity).

Now these use-cases are shaped:
 - test expression of singularity  at point and detect its kind.
 - find singulars on the segment


Links about singularity: http://en.wikipedia.org/wiki/Mathematical_singularity http://en.wikipedia.org/wiki/Classification_of_discontinuities http://www.wolframalpha.com/input/?i=limit%28sin%28x%29%2C+x%2C+oo%29

Original issue for #5341: http://code.google.com/p/sympy/issues/detail?id=2242
Original author: https://code.google.com/u/109448925098397033296/
Referenced issues: #4004, #5299, #5196, #4157, #4215
Original owner: https://code.google.com/u/109448925098397033296/

