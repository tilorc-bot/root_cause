# 11174: solveset should not consider assumptions 

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#11174](https://github.com/sympy/sympy/issues/11174) |
| **State** | open |
| **Labels** | `solvers.solveset` |
| **Opened** | 2016-05-28 |
| **Updated** | 2020-06-24 |

## Body

```
In [1]: solveset(x + y - 2, x )
Out[1]: {-y + 2}

In [2]: solveset(x + y - 2, x ,S.Reals)
Out[2]: (-∞, ∞) ∩ {y}

In [3]: x, y, z = symbols('x, y, z', real = True)

In [4]: solveset(x + y - 2, x ,S.Reals)
Out[4]: {-y + 2}
```

In 2nd case Intersection is not expected.

Also in some other cases like : 

```
In [1]: from sympy.solvers.solveset import invert_complex, invert_real

In [2]: invert_real(z**y, t, z)
---------------------------------------------------------------------------
ValueError                                Traceback (most recent call last)
<ipython-input-2-33ff42818610> in <module>()
----> 1 invert_real(z**y, t, z)

/root/sympy/sympy/solvers/solveset.pyc in invert_real(f_x, y, x, domain)
    104 
    105 def invert_real(f_x, y, x, domain=S.Reals):
--> 106     return _invert(f_x, y, x, domain)
    107 
    108 

/root/sympy/sympy/solvers/solveset.pyc in _invert(f_x, y, x, domain)
     94 
     95     if domain.is_subset(S.Reals):
---> 96         x, s = _invert_real(f_x, FiniteSet(y), x)
     97     else:
     98         x, s = _invert_complex(f_x, FiniteSet(y), x)

/root/sympy/sympy/solvers/solveset.pyc in _invert_real(f, g_ys, symbol)
    165             else:
    166                 if not base.is_positive:
--> 167                     raise ValueError("x**w where w is irrational is not "
    168                                      "defined for negative x")
    169                 return _invert_real(base, res, symbol)

ValueError: x**w where w is irrational is not defined for negative x

In [3]: z = symbols('z', positive = True)

In [4]: invert_real(z**y, t, z)
Out[4]: 
⎛       ⎧      ⎛⎧        ⎢y⎥                           ⎞⎫⎞
⎜       ⎪      ⎜⎪      2⋅⎢─⎥                           ⎟⎪⎟
⎜       ⎪y ___ ⎜⎪        ⎣2⎦                           ⎟⎪⎟
⎜z, ℝ ∩ ⎨╲╱ t ⋅⎜⎨y ____                                ⎟⎬⎟
⎜       ⎪      ⎜⎪╲╱ -1        for Mod(y, 2) = 1 ∧ t < 0⎟⎪⎟
⎜       ⎪      ⎜⎪                                      ⎟⎪⎟
⎝       ⎩      ⎝⎩     1               otherwise        ⎠⎭⎠
```

