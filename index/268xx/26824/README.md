# 26824: Construct FormalPowerSeries from known expansion

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#26824](https://github.com/sympy/sympy/issues/26824) |
| **State** | open |
| **Labels** | `Documentation`, `series` |
| **Opened** | 2024-07-17 |
| **Updated** | 2025-02-10 |

## Body

Sorry for this apparently simple question but I’m unable to find an answer on google or in the docs.

I already know the formal power series of a function. And I’m able to construct a SeqFormula whose terms match this expansion.

Now I’d like to compute multiplication, and inverse, of this formal series. From the doc it seems the FormalPowerSeries class supports exactly what I want, but there is no documented way to actually construct a FormalPowerSeries object.

Can I ask how to construct a FormalPowerSeries object from a known expansion?
