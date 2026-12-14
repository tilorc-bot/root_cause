# 23221: MatrixSymbol as a function of a scalar Symbol

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#23221](https://github.com/sympy/sympy/issues/23221) |
| **State** | open |
| **Labels** | `matrices.expressions` |
| **Opened** | 2022-03-09 |
| **Updated** | 2023-01-02 |

## Body

I've never seen a proper functionality for symbolic matrix manipulation, such as MatrixSymbol in any CAS. Thanks for adding this great feature!
I would need one tiny change to it, such that it reveals it's power for the community of robotics and control engineering: the Matrix needs to be dependent on a scalar Symbol, so that I can differentiate w.r.t. this time Symbol.
I've asked https://stackoverflow.com/questions/71362669/abstract-matrix-algebra-and-calculus-in-sympy here and found no way to do this (in doc, code, asking, searching,...).

It seems to me there would be some dirty hacks achieving the functionality of some sorts:
converting to a matrix and back or similar. However, the greatest thing would be if one could take a Matrix and convert it to a SymbolicMatrix and do some symbolic math with it and then convert back.
If this is too difficult having some sort of FunctionalMatrix could also do the trick I think. I'm thinking of a SymbolicMatrix similar to a scalar Function type.


