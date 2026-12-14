# 12412: Poly(..).as_dict() different keys for expr and expr.n()

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#12412](https://github.com/sympy/sympy/issues/12412) |
| **State** | open |
| **Labels** | `polys` |
| **Opened** | 2017-03-24 |
| **Updated** | 2019-03-11 |

## Body

```python
>>> s = x*cos(30) + y*cos(60) - 10*cos(15)
>>> Poly(s).as_dict()
{(1, 0, 0, 1, 0): 1, (0, 1, 0, 0, 1): 1, (0, 0, 1, 0, 0): -10}
>>> Poly(s.n()).as_dict()
{(0, 1): -0.952412980415156, (1, 0): 0.154251449887584, (0, 0): 7.59687912858821}

```

