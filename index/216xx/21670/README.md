# 21670: limit how complex nsimplify can be

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#21670](https://github.com/sympy/sympy/issues/21670) |
| **State** | open |
| **Labels** | `simplify` |
| **Opened** | 2021-06-27 |
| **Updated** | 2021-06-27 |

## Body

Here is a very good aproximation for 1477/15936...it's just not very simple. Perhaps there should be some measure/conditions so these sorts of expressions are not returned without effort:
```python
>>> q=S('1477/15936')
>>> nsimplify(q)
2**(119/171)*3**(131/171)*5**(79/342)*7**(109/114)/378
>>> (q-nsimplify(q)).n()
-2.52490318477142e-19
```
