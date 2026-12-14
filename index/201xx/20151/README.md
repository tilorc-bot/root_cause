# 20151: Support for Iverson Bracket operator

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#20151](https://github.com/sympy/sympy/issues/20151) |
| **State** | open |
| **Labels** | `functions`, `functions.elementary.piecewise` |
| **Opened** | 2020-09-26 |
| **Updated** | 2022-12-24 |

## Body

Currently, one can emulate the Iverson Bracket in this way:

```python
def IversonBracket(expr):
    return Piecewise((1, expr),(0,True))
```
which looks the following way when pretty-printed:

```
In [174]: IversonBracket(i ** k <= n)
Out[174]: 
⎧            k
⎪1  for n ≥ i 
⎨             
⎪0  otherwise 
⎩             

```

But it would be nice if it were rendered instead using the Greek letter χ and the square brackets [ ].

How do people feel about this?
