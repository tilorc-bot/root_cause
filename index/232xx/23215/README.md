# 23215: Inconsistencies in float + int

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#23215](https://github.com/sympy/sympy/issues/23215) |
| **State** | open |
| **Labels** | `core`, `floats` |
| **Opened** | 2022-03-07 |
| **Updated** | 2022-03-09 |

## Body

Using sympy 1.10 I get a float when adding a float and an integer except in some cases where the result is an integer. Shouldn't all these result in floats since they are all approximations?

```python
sympy.Float(1.0) + sympy.Integer(0)
Out[1]: 
1.00000000000000

sympy.Float(0.0) + sympy.Integer(1)
Out[2]: 
1.00000000000000

sympy.Float(0.0) + sympy.Integer(0)
Out[3]: 
0

sympy.Float(0.0) + sympy.Float(0.0)
Out[4]: 
0
```

A further argument below. 0.0 + 0.0 is seen as rational, but 0.0 is unknown to be rational. 

```python
(sympy.Float(0.0) + sympy.Float(0.0)).is_rational
Out[5]: True

(sympy.Float(0.0)).is_rational
```
