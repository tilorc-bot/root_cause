# 23297: CSE doesn't always extract sub-expressions in Add

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#23297](https://github.com/sympy/sympy/issues/23297) |
| **State** | open |
| **Labels** | `simplify` |
| **Opened** | 2022-03-27 |
| **Updated** | 2022-03-30 |

## Body

Since 19c715920e52337d124dda63abdc056f56ec094e I have noticed a negative change when using the CSE in SymPy. The following example should demonstrate my problem

Before 19c715920e52337d124dda63abdc056f56ec094e:

```python
>>> import sympy as sp
>>> var = sp.symbols("a b c d")

>>> test = -var[0] + var[3]/9 + var[2]**2/2 + var[2]/3, -var[1] + var[3]/9 + var[2]**2/2 - var[2]/3
>>> cse(test)
([(x0, c/3), (x1, c**2/2 + d/9)], [-a + x0 + x1, -b - x0 + x1])
```


After 19c715920e52337d124dda63abdc056f56ec094e:

```python
>>> import sympy as sp
>>> var = sp.symbols("a b c d")

>>> test = -var[0] + var[3]/9 + var[2]**2/2 + var[2]/3, -var[1] + var[3]/9 + var[2]**2/2 - var[2]/3
>>> cse(test)
([(x0, c/3), (x1, c**2)], [-a + d/9 + x0 + x1/2, -b + d/9 - x0 + x1/2])
```


The second version does not find the replacements for the divisions and yields more complicated terms than the first old version. Thus from my perspective, the CSE has lost some of its power
