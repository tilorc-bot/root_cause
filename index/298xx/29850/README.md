# 29850: bug: absolute value of this trig function got negative value

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#29850](https://github.com/sympy/sympy/issues/29850) |
| **State** | open |
| **Labels** | `Wrong Result`, `assumptions`, `core.evalf` |
| **Opened** | 2026-06-07 |
| **Updated** | 2026-06-13 |

## Body

I am using the latest (master branch) of sympy (via `isympy` with `python` interpreter).

```
>>> Abs(atan(11774* sec(19*pi/500-26944))) < 0
True

```

The result is obviously not correct (absolute value of real number cannot be negative)!!!


