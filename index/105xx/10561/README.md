# 10561: pprinting inconsistent: sympy.subs() with noncommutative symbols

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#10561](https://github.com/sympy/sympy/issues/10561) |
| **State** | open |
| **Labels** | `printing` |
| **Opened** | 2016-02-09 |
| **Updated** | 2016-02-09 |

## Body

This issue is in reference to an [issue](http://www.github.com/jupyter/notebook/issues/1070/) on jupyter. There, opening a ticket on sympy was suggested.

pprinting (init_printing()) gives inconsistent output when confronted when using sympy.subs() with noncommutative symbols:

Inconsistent behavior with pprinting:

```
import sympy as sp
sp.init_printing()
a = sp.symbols('a')
b = sp.symbols('b', commutative=False)
c = sp.symbols('c')
ex = - a
ex.subs(a, b + c)
−c+b
expected: - (b + c)
```

Expected and correct behavior without pprinting :

```
import sympy as sp
a = sp.symbols('a')
b = sp.symbols('b', commutative=False)
c = sp.symbols('c')
ex = - a
ex.subs(a, b + c)
-(b + c)
```

The issue does not arise when using commutative symbols. In similar fashion one gets more unexpected behavior (double minus sign):

```
import sympy as sp
sp.init_printing()
a = sp.symbols('a')
b = sp.symbols('b', commutative=False)
c = sp.symbols('c')
ex = - a
ex.subs(a, -b - c)
−−c−b
```

This again does not appear without the init_printing() statement. Again, the noncommutative part does not pick up the minus sign. However, If both b and c are noncommutative, one of them will still show the correct sign, be it accidental or not. In any case, the internal representation seems to be correct, as the issue disappears when turning of init_printing() or when further manipulating (e.g. simplify() ) the expression.

versions:
Jupyter notebook 4.1.0
Python 2.7.6
Sympy 

