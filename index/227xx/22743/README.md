# 22743: Optional dependency test VERY slow

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#22743](https://github.com/sympy/sympy/issues/22743) |
| **State** | open |
| **Labels** | `Performance`, `solvers`, `stats` |
| **Opened** | 2021-12-22 |
| **Updated** | 2022-01-03 |

## Body

From a recent PR, optional dependencies

```
sympy/stats/tests/test_continuous_rv.py::test_uniform_P - Took 1796.416 seconds
```

For the standard test in same PR it is still slow, but much, much faster:

```
sympy/stats/tests/test_continuous_rv.py::test_uniform_P - Took 12.422 seconds
```

From a PR from end of October (optional dependencies):

```
sympy/stats/tests/test_continuous_rv.py::test_uniform_P - Took 1075.193 seconds
5694
```

which may be within "randomness", but still...

A PR last tested in August, the whole optional dependencies test took 21 minutes compared to 52 minutes for the current one...

No idea what possibly could cause this to happen, but stats and solve may be involved...
