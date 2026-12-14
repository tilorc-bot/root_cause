# 30799: how to properly show an unreduced fraction/Rational

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#30799](https://github.com/sympy/sympy/issues/30799) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2026-10-22 |
| **Updated** | 2026-10-22 |

## Body

In #27949, the ability to represent an unreduced fraction was deprecated. In the educational context this is a natural form of a fraction to want to work with. Is there a recommended way to represent such fractions?

```python
>> Rational(2,4,gcd=1)
<python-input-74>:1: SymPyDeprecationWarning:

gcd is deprecated in Rational, use nsimplify instead

See https://docs.sympy.org/latest/explanation/active-deprecations.html#deprecated-rational-gcd
for details.

This has been deprecated since SymPy version 1.11. It
will be removed in a future version of SymPy.

2/4
>>> _+1
6/4
>>> 2*_
6/2
>>> _+S(1)/4
13/4

>>> ratio = lambda p, q: Mul(p, Pow(q, -1, evaluate=False), evaluate=False)
>>> ratio(2, 4)
2/4
>>> _+1
2/4 + 1
>>> 2*_
4/4 + 2
>>> _+S.Half/2  # 2 + 5/4?  4/4 + 9/4? no, 1 + 9/4
1 + 9/4
>>> _.doit()
13/4

>>> UnevaluatedExpr(ratio(2,4))
2/4
>>> _+1
1 + 2/4
>>> 2*_
2*(1 + 2/4)
>>> _+S(1)/4
1/4 + 2*(1 + 2/4)
>>> expand(_)
9/4 + 2*(1/2)

>>> Symbol('2')/4
2/4
>>> _+1
2/4 + 1
>>> 2*_
2/2 + 2
>>> _+S(1)/4
2/2 + 9/4

>>> 2/Symbol('4')
2/4
>>> _+1
1 + 2/4
>>> 2*_
2 + 4/4
>>> _+S(1)/4
9/4 + 4/4

>>> Symbol('2')/4
2/4
>>> latex(_)
\\frac{2}{4}
>>> eq = Symbol('2')/4+Symbol('3')/6
>>> f"{eq} = {S(str(eq))}"
'2/4 + 3/6 = 1'
```

Perhaps a section in gotchas, tutorial or documentation would be good to add, making a suggestion of how to do this.
