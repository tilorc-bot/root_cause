# 16800: Substituting symbols with SparseMatrix in simple expressions raises ValueError

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#16800](https://github.com/sympy/sympy/issues/16800) |
| **State** | open |
| **Labels** | `core`, `matrices`, `matrices.expressions` |
| **Opened** | 2019-05-10 |
| **Updated** | 2019-05-15 |

## Body

I'm trying to substitute symbols in an expression with SparseMatrix. This issue was discussed earlier on Gitter @asmeurer . The following code reproduces the error:

```
a = smp.SparseMatrix([[1, 2], [3, 4]])
b = smp.Matrix([[1, 2], [3, 4]])
c, d = smp.symbols('c d')
(c + d).subs([(c, a), (d, b)], simultaneous=True)
Traceback (most recent call last):
  File "<input>", line 5, in <module>
  File "/home/hcui7/miniconda3/envs/dian/lib/python3.7/site-packages/sympy/core/basic.py", line 984, in subs
    d = Dummy(commutative=new.is_commutative)
  File "/home/hcui7/miniconda3/envs/dian/lib/python3.7/site-packages/sympy/core/symbol.py", line 343, in __new__
    cls._sanitize(assumptions, cls)
  File "/home/hcui7/miniconda3/envs/dian/lib/python3.7/site-packages/sympy/core/symbol.py", line 178, in _sanitize
    '%scommutativity must be True or False.' % whose)
ValueError: Dummy commutativity must be True or False.
```

If `c` and `d` are `MatrixSymbol` with the correct shape, `subs` works but `doit` gives an AttributeError
```
a = smp.SparseMatrix([[1, 2], [3, 4]])
b = smp.Matrix([[1, 2], [3, 4]])
c, d = MatrixSymbol('c', 2, 2), MatrixSymbol('d', 2, 2)
(c*d).subs([(c, a), (d, b)])
(c*d).subs([(c, a), (d, b)]).doit()
Traceback (most recent call last):
  File "<input>", line 5, in <module>
  File "/home/hcui7/miniconda3/envs/dian/lib/python3.7/site-packages/sympy/matrices/expressions/matmul.py", line 138, in doit
    expr = canonicalize(MatMul(*args))
  File "/home/hcui7/miniconda3/envs/dian/lib/python3.7/site-packages/sympy/strategies/core.py", line 11, in exhaustive_rl
    new, old = rule(expr), expr
  File "/home/hcui7/miniconda3/envs/dian/lib/python3.7/site-packages/sympy/strategies/core.py", line 95, in switch_rl
    return rl(expr)
  File "/home/hcui7/miniconda3/envs/dian/lib/python3.7/site-packages/sympy/strategies/core.py", line 85, in do_one_rl
    result = rl(expr)
  File "/home/hcui7/miniconda3/envs/dian/lib/python3.7/site-packages/sympy/matrices/expressions/matmul.py", line 190, in any_zeros
    for arg in mul.args]):
  File "/home/hcui7/miniconda3/envs/dian/lib/python3.7/site-packages/sympy/matrices/expressions/matmul.py", line 190, in <listcomp>
    for arg in mul.args]):
  File "/home/hcui7/miniconda3/envs/dian/lib/python3.7/site-packages/sympy/matrices/matrices.py", line 2141, in __getattr__
    "%s has no attribute %s." % (self.__class__.__name__, attr))
AttributeError: ImmutableSparseMatrix has no attribute is_ZeroMatrix.
```
