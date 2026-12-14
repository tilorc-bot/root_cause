# 18281: evalf should always evaluate complex expressions in a FiniteSet to standard form

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#18281](https://github.com/sympy/sympy/issues/18281) |
| **State** | open |
| **Labels** | `core.evalf` |
| **Opened** | 2020-01-09 |
| **Updated** | 2020-01-19 |

## Body

evalf should always evaluate complex expressions in a FiniteSet to standard form, shouldn't it?

```
In [1]:r=solveset(x**4+3*x**2+2*x+1)
In [2]: print(r.evalf())
FiniteSet(-1.74697789611327*I + 0.707106781186548*(-1 + 0.753397007321344*(-0.292306411107734 - I)**0.333333333333333 + 0.753397007321344*(-0.292306411107734 + I)**0.333333333333333)**0.5, -0.438990337475312*I - 0.707106781186548*(-1 + 0.753397007321344*(-0.292306411107734 - I)**0.333333333333333 + 0.753397007321344*(-0.292306411107734 + I)**0.333333333333333)**0.5, -0.707106781186548*(-1 + 0.753397007321344*(-0.292306411107734 - I)**0.333333333333333 + 0.753397007321344*(-0.292306411107734 + I)**0.333333333333333)**0.5 + 0.438990337475312*I, 0.707106781186548*(-1 + 0.753397007321344*(-0.292306411107734 - I)**0.333333333333333 + 0.753397007321344*(-0.292306411107734 + I)**0.333333333333333)**0.5 + 1.74697789611327*I)
```
But
```
In [3]: for v in r.args:
   print(v.evalf())
-0.349745826211722 - 0.438990337475312*I
0.349745826211722 - 1.74697789611327*I
-0.349745826211722 + 0.438990337475312*I
0.349745826211722 + 1.74697789611327*I
```


...
