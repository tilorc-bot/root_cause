# 24086: Sympy 1.10+ erro when creating Piecewises with equations containing booleans: Booleans appear in AttributeError: 'BooleanTrue' object has no attribute 'as_coeff_Add' error when creating a piecewise

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#24086](https://github.com/sympy/sympy/issues/24086) |
| **State** | open |
| **Labels** | `core.relational` |
| **Opened** | 2022-09-26 |
| **Updated** | 2022-09-26 |

## Body

I get the following error when I'm trying to turn the following into a piecewise. This is (part of) what I'm getting from a compiler ranslating MathML.

**This issue seems to be happening with 1.10. and 1.11.1,, but does not happenw ith sympy 1.9**

```
>>> eqs
(_1, Eq(Eq(_Ax, _0), True))
>>> sympy.Piecewise(eqs)
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
  File "C:\Users\uczmh2\Desktop\chaste_codegen\lib\site-packages\sympy\functions\elementary\piecewise.py", line 145, in __new__
    r = cls.eval(*newargs)
  File "C:\Users\uczmh2\Desktop\chaste_codegen\lib\site-packages\sympy\functions\elementary\piecewise.py", line 190, in eval
    cond = cond.replace(
  File "C:\Users\uczmh2\Desktop\chaste_codegen\lib\site-packages\sympy\core\basic.py", line 1577, in replace
    rv = walk(self, rec_replace)
  File "C:\Users\uczmh2\Desktop\chaste_codegen\lib\site-packages\sympy\core\basic.py", line 1562, in walk
    rv = F(rv)
  File "C:\Users\uczmh2\Desktop\chaste_codegen\lib\site-packages\sympy\core\basic.py", line 1570, in rec_replace
    v = _value(expr, result)
  File "C:\Users\uczmh2\Desktop\chaste_codegen\lib\site-packages\sympy\core\basic.py", line 1536, in <lambda>
    _value = lambda expr, result: value(expr)
  File "C:\Users\uczmh2\Desktop\chaste_codegen\lib\site-packages\sympy\core\relational.py", line 52, in _canonical_coeff
    b, l = rel.lhs.as_coeff_Add(rational=True)
AttributeError: 'BooleanTrue' object has no attribute 'as_coeff_Add'
```

