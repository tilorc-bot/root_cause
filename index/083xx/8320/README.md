# 8320: Limits in sympy

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#8320](https://github.com/sympy/sympy/issues/8320) |
| **State** | open |
| **Labels** | `Enhancement`, `series` |
| **Opened** | 2014-10-26 |
| **Updated** | 2014-10-27 |

## Body

Sympy functions are complex by default and (presumably) defined in domains of the complex plane.
They are typically analytic or meromorphic (possibly apart from anonymous functions). The limits of such functions at isolated points in the complement of their domain of definition are easily classified.

If the limit exists and is finite, the function can be continued to the point and the continuation is analytic. An example is `sin(x)/x` at the origin. This is the so-called _removable singularity_ case.
If the limit exist but is infinite, the function has a _pole_, i.e, is meromorphic, at the point. Limits of these types can usually be determined by series expansions.

If no limit (neither finite nor infinite) exists, the function has an _essential singularity_. In this case there is no Laurent series expansion at the exceptional point. In sympy this could be indicated by the PoleError exception. The behaviour of such a function is rather wild. By the [Casorati-Weierstrass theorem](http://en.wikipedia.org/wiki/Casorati%E2%80%93Weierstrass_theorem) the function comes arbitrarily close to any complex value in every neighbourhood, however small, of the exceptional point.

Thus, in the case of an essential singularity, limits have to be studied differently. Instead of approaching the limit point from any direction in the neighbourhood, the argument is restricted to a line (or arc), usually the real line. Such limits occur typically in the evaluation of _improper integrals_. This seems to be the default behaviour in sympy. A case in point is `x*sin(1/x)` which has an essential singularity at the origin but still has the limit 0 when restricted to the real line.

These remarks suggest the following approach to limits. First, by using series expansions (or other types of 'heuristics') the possibility of a removable singularity or a pole is examined.  If this does not give results, the function is restricted to a line and more refined methods are used (Hardy fields as in Gruntz's thesis).

There remains the question, how to make `limit()` do this. One possibility might be to use `dir=None`
to indicate that all directions in a complex neighbourhood are to be considered.

