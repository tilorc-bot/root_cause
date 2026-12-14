# 27819: PolyRing: Issue in index Method of PolyRing When Using String as Generator

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#27819](https://github.com/sympy/sympy/issues/27819) |
| **State** | open |
| **Labels** | `polys` |
| **Opened** | 2025-03-24 |
| **Updated** | 2025-03-24 |

## Body

```python
>>> from sympy import QQ
>>> from sympy.polys.rings import PolyRing
>>> R = PolyRing('x', QQ)
>>> x = R.gens[0]
>>> f = 1 + x + x**2
>>> f.diff('x')
Traceback (most recent call last):
  File "/Users/jatinbhardwaj/Documents/Github/sympy/sympy/polys/rings.py", line 440, in index
    i = self.symbols.index(gen)
ValueError: tuple.index(x): x not in tuple
During handling of the above exception, another exception occurred:
Traceback (most recent call last):
  File "<input>", line 1, in <module>
  File "/Users/jatinbhardwaj/Documents/Github/sympy/sympy/polys/rings.py", line 2378, in diff
    i = ring.index(x)
  File "/Users/jatinbhardwaj/Documents/Github/sympy/sympy/polys/rings.py", line 442, in index
    raise ValueError("invalid generator: %s" % gen)
ValueError: invalid generator: x
```

Basically this issue arise in the `index` method of `PolyRing` as for the string case it refer to the `symbols` attribute of the ring which is a `tuple of sympy symbols` and try to compare with a string. which is a main reason of this issue.
https://github.com/sympy/sympy/blob/3df2d251e35b9776b75ab262d332639801f223da/sympy/polys/rings.py#L438-L442

### Quick fix will be the convert pass `str gen` to sympy symbols before comparison or other way arround.
