# 12789: octave_code: incorrect matrix arithmetic

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#12789](https://github.com/sympy/sympy/issues/12789) |
| **State** | open |
| **Labels** | `codegen`, `matrices`, `printing` |
| **Opened** | 2017-06-23 |
| **Updated** | 2017-06-23 |

## Body

Octave/Matlab makes a distinction between multiply and elementwise multiply (hadamard).  Same for exponentiation.  codegen assumes that folks will want to vectorize arithmetic over symbols.  For example:
````
>>> octave_code(4*x**3*y)
'4*x.^3.*y'
````

But our logic to decide which operation to use could be improved.  This is mostly heuristic so I'm sure there will always be corner cases, but here's a few things we get wrong:

````
>>> A = Matrix([[1,2],[3,4]])h
>>> f = S(2)**A       # or x**A
>>> f
2**Matrix([
[1, 2],
[3, 4]])
>>> octave_code(f)
'2.^[1 2;\n3 4]'

>>> g = Mul(A, A, evaluate=False)
>>> octave_code(g)
'[1 2;\n3 4].*[1 2;\n3 4]'
````
(these cases should be `^` and `*` respectively).

Perhaps the logic should be `a**b` should be use `^` if there are any matrices in the expression (such as in `x * Mul(A, A, evaluate=False)`).
