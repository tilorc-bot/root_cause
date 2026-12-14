# 19082: binomial._eval_Mod problems for composite modulus

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#19082](https://github.com/sympy/sympy/issues/19082) |
| **State** | open |
| **Labels** | `functions` |
| **Opened** | 2020-04-06 |
| **Updated** | 2020-04-10 |

## Body

```python
>>> binomial(5, 3)
10
>>> [binomial(5,3)%i for i in range(9,18)]
[1, 0, 10, 10, 10, 10, 10, 10, 10]
>>> [binomial(5, 3, evaluate=False) % i for i in range(9,18)]
[3, 0, 10, 6, 10, 2, 0, 14, 10]
>>> list(range(9,18))
[9, 10, 11, 12, 13, 14, 15, 16, 17]
```
It appears to only be correct when the binomial value equals the modulus or when the modulus is prime.
