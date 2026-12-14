# 20547: Simplification of trignometric expression

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#20547](https://github.com/sympy/sympy/issues/20547) |
| **State** | open |
| **Labels** | `simplify` |
| **Opened** | 2020-12-05 |
| **Updated** | 2020-12-13 |

## Body

```
import sympy as sm
k1, D, z, Ca0, l = sm.symbols("k_1 D z, Ca0 L")
C = sm.Function("C")

sm.trigsimp(sm.factor(sm.dsolve(D*C(z).diff(z, 2)-k1*C(z), C(z), ics={C(0):Ca0, C(z).diff(z).subs(z, l):0}).rewrite(sm.cos)))
```

gives 
![image](https://user-images.githubusercontent.com/40588378/101256678-762f1400-3745-11eb-8f9e-00435c4233dd.png)



Can the solution be simplified to this  ?

![image](https://user-images.githubusercontent.com/40588378/101256875-85ae5d00-3745-11eb-83a5-8efe5558819f.png)

