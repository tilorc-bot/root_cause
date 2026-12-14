# 18971:  Discussion - Index-calculus algorithm

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#18971](https://github.com/sympy/sympy/issues/18971) |
| **State** | open |
| **Labels** | `matrices`, `ntheory` |
| **Opened** | 2020-03-27 |
| **Updated** | 2026-09-26 |

## Body

I am thinking of implementing this algorithm, but i wanted to ask something. This is a fast 
sub-exponential time algorithm for discrete log.
In the algorithm we require to solve a system of modular equation which will require the use of `inv_mod` from matrices but i am hesitant to use this cause the inverse calculation is really slow and it will make index-calculus algorithm painfully slow as soon as we need a `inv_mod` of big matrices.
So i was thinking of implementing a separate `inv_mod` function  in number theory module solely designed for this algorithm.
