# 11704: S("decimal") don't is created correctly

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#11704](https://github.com/sympy/sympy/issues/11704) |
| **State** | open |
| **Labels** | `core`, `core.evalf`, `floats` |
| **Opened** | 2016-10-08 |
| **Updated** | 2019-05-09 |

## Body

Hi, like the last issue:

```
>>> a=S("2.1")
>>> N(a, 100)
2.100000000000000088817841970012523233890533447265625000000000000000000000000000000000000000000000000
```

Thx. Cya.

