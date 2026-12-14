# 28804: solution for pair of equations in cos and sin

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#28804](https://github.com/sympy/sympy/issues/28804) |
| **State** | open |
| **Labels** | `solvers.solve` |
| **Opened** | 2025-12-20 |
| **Updated** | 2025-12-30 |

## Body

Although a solution is possible, non-trivial arguments on the `cos` and `sin` cause an error to be raised for this system as reported [here](https://groups.google.com/g/sympy/c/HByNsrMz22I):

```python
a,b,x,y,l1,l2, A, B=symbols('a b x y l1 l2 A B')
eq = [l1*cos(a)+l2*cos(a+b)-x, l1*sin(a)+l2*sin(a+b)-y]  # SymPy can solve if `a+b` is just `b`
eq=[i.expand(trig=1).rewrite(exp).subs(exp(I*a), A).subs(exp(I*b), B).as_numer_denom()[0] for i in eq]
g = groebner(eq, (A,B))
s=[(i,j) for i,j in solve(g, (A,B),simplify=0,verify=0) if i!=0 and j!=0]  # solutions for (A, B) where A = exp(I*a) and B = exp(I*b)
```

I think solution is also dependent on being real when: `(l1-l2)**2 <= x**2+y**2 <= (l1+l2)**2`.

