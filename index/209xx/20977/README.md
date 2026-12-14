# 20977: Square-free partial fraction decomposition

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#20977](https://github.com/sympy/sympy/issues/20977) |
| **State** | open |
| **Labels** | `polys` |
| **Opened** | 2021-02-19 |
| **Updated** | 2021-02-19 |

## Body

There is square-free partial fraction decomposition that is based on square free factorization of denominator which could be used internally for integral module, but I think that that can be made as a public API as [Mathematica](https://reference.wolfram.com/language/ref/ApartSquareFree.html)
I previously have a need of this to develop some Hermite reduction solvers for educational purposes.

Also although the [documentation](https://docs.sympy.org/latest/modules/polys/reference.html#partial-fraction-decomposition) says 'undertermined coefficients method' I think that this is misleading conceptually, and can rather be documented as 'partial fraction decomposition up to irreducible factors of denominator'. 
Also, partial fraction decomposition can also be computed by solving polynomial diophantine equations and polynomial divisions, rather than solving linear equations, (which is done in *Manuel Bronstein, Symbolic Integration 1, Ch1*) but I'm not sure if solving undetermined coefficients was more efficient than this or not.

Also, we would need a mechanism to recognize already-factored denominators `1/(x-1)/(x-2)...`that could be given from users, rather than expanding all denominators and factoring it all again, which could give some trivial improvement for some usage.
