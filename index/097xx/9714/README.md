# 9714: Since new assumptions `refine` is horribly slow (2000x slower)

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#9714](https://github.com/sympy/sympy/issues/9714) |
| **State** | open |
| **Labels** | `Performance`, `assumptions` |
| **Opened** | 2015-07-22 |
| **Updated** | 2016-04-11 |

## Body

I noticed a dramatic slow-down of `refine` for some work I was doing.
So I wrote a benchmark and ran it using the new benchmark suite of SymPy:
https://github.com/sympy/sympy_benchmarks/pull/12

Here are the results:
http://hera.physchem.kth.se/~sympy_asv/refine/#refine.TimeRefine01.time_refine

It looks as if #2508 is the source of this performance regression.
Hopefully the new assumptions have plenty of room for optimizations...

@asmeurer @certik @debugger22 

