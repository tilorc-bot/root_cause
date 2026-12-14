# 20034: Bug in sympy.integrate for complex valued integrands?

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#20034](https://github.com/sympy/sympy/issues/20034) |
| **State** | open |
| **Labels** | `already solved in master`, `integrals`, `polys` |
| **Opened** | 2020-09-02 |
| **Updated** | 2024-03-15 |

## Body

The output of the code snippet
```
import sympy as sp
z = sp.Symbol("z", real=True)
x = 1 + 1j
a = sp.integrate(sp.exp(x * z), (z, 0, 1)).n()
b = sp.integrate(sp.exp(x * z).expand(complex=True), (z, 0, 1)).n()
print(a)
print(b)
```
is
```
2.75604922709473 + 0.818661347262957*I
1.37802461354736 + 0.909330673631479*I
```
but actually `a` and `b` should have the same value. Even more weird is the fact that the value of `a` is alternating. Or I miss something?
