# 12573: Units broken in 1.0.1 (master branch)

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#12573](https://github.com/sympy/sympy/issues/12573) |
| **State** | open |
| **Labels** | `physics.units` |
| **Opened** | 2017-04-20 |
| **Updated** | 2019-04-19 |

## Body

Here's a simple unit conversion code.
```
import sympy.physics.units as u
(u.m/u.nm).n()
```
python3 + sympy 1.0.1 (current master branch, commit 4138c0fbf459e69bdbebddca6cc39afdce0a74fa)  gives `meter/nanometer`.
python3 + sympy 1.0.0 gives `1000000000.00000`.

