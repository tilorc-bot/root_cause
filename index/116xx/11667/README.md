# 11667: limit(1/x, x, 0) == oo ??

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#11667](https://github.com/sympy/sympy/issues/11667) |
| **State** | open |
| **Labels** | `limits`, `series` |
| **Opened** | 2016-09-27 |
| **Updated** | 2020-05-30 |

## Body

Hi, well, what definition of limit are you using? or this is a bug.

```
>>> limit(1/x, x, 0)
oo
>>> limit(1/x, x, 0, '+')
oo
>>> limit(1/x, x, 0, '-')
-oo
```

I search if this issue exist and i can't found it, if i search bad close it please.

Thx. Cya.

