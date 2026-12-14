# 11782: Improve calculations of Lobatto points

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#11782](https://github.com/sympy/sympy/issues/11782) |
| **State** | open |
| **Labels** | `polys` |
| **Opened** | 2016-10-27 |
| **Updated** | 2019-03-13 |

## Body

Per @nschloe comment in https://github.com/sympy/sympy/pull/11728#issuecomment-256768504:

> Explicit root-finding in polynomials is probably one of the worst things you can do for finding Lobatto points. There's a whole body of literature on how to do it better. See, e.g., [Gautschi2000](https://www.cs.purdue.edu/homes/wxg/Lobatto.ps) or Golub's classical eigenvalue approach. State of the art is probably [Laurie2001](http://www.sciencedirect.com/science/article/pii/S0377042700005069).

