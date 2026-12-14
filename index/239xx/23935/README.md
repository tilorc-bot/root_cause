# 23935: Result of binomial() depends on input's types

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#23935](https://github.com/sympy/sympy/issues/23935) |
| **State** | open |
| **Labels** | `functions` |
| **Opened** | 2022-08-15 |
| **Updated** | 2022-10-04 |

## Body

I noticed the following behavior of the `binomial()` function:

```python
>>> import sympy
>>> sympy.__version__
'1.10.1'
>>> sympy.binomial(-1, 3)
-1
>>> sympy.binomial(-1, 3.0)
zoo
>>> sympy.binomial(-1.0, 3)
-1.00000000000000
>>> sympy.binomial(-1.0, 3.0)
nan

```

Is this intentional? [The docs](https://docs.sympy.org/latest/modules/functions/combinatorial.html#binomial) do not seem to mention the type of the input, and personally, I find this behavior at least confusing if not dangerous.
