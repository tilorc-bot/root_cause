# 27310: BooleanFunction.equals - must symbols be the same?

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#27310](https://github.com/sympy/sympy/issues/27310) |
| **State** | open |
| **Labels** | `logic` |
| **Opened** | 2024-11-25 |
| **Updated** | 2024-11-25 |

## Body

The `equals` method will return False for two expressions that have the same truth table if the variables are not the same. The problem with this, however, is that variables might be present in one expression that are actually redundant:

```python
>>> x2,x3,x4,x5 = symbols('x2:6')
>>> eq = (x3 | x5)&(x1 | x3 | x4) & (x3 | x4 | ~x5) & (x2 | x3 | x4 | x5) & (x1 | x2 | x3 | x4 | ~x5) & (x1 | x3 | x4 | x5 | ~x3) & (x1 | x2 | x3 | ~x3 | ~x4)
>>> s = simplify(eq); s
x3 | (x4 & x5)
>>> s.equals(b)
False
>>> truth(s, eq, eq)  # see below
True
```

The option to convert both to a canonical expression with `to_anf` exists, but for a large expression this is very slow. The expression above takes about 2 seconds while the use of the truth table is nearly instantaneous.

```python
def truth(a,b,ref):
    s = list(ordered(ref.free_symbols))
    return all(i==j for i,j in zip(truth_table(a,s),truth_table(b,s)))
```

We don't need a new function, we just need to check that the smaller set of expression's free symbols is covered by the other expression.
For `a.equals(b)` check
```python
fa = a.free_symbols
fb = b.free_symbols
if fa-fb and fb-fa:
    raise error
# continue with truth table test
```
