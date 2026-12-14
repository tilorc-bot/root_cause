# 17959: Autowrap tests skipped on Travis

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#17959](https://github.com/sympy/sympy/issues/17959) |
| **State** | open |
| **Labels** | `Testing`, `Travis` |
| **Opened** | 2019-11-25 |
| **Updated** | 2019-11-25 |

## Body

The tests in `sympy/external/tests/test_autowrap.py` are skipped in the optional dependency build on Travis. This is because here
https://github.com/sympy/sympy/blob/2662c098cb19fb48c821ca890d6d664a2efda555/sympy/external/tests/test_autowrap.py#L14-L21
something fails and we get `f2pyworks=False`.

I have tested not catching the exception from autowrap to see what it looks like in #17950.

It seems that there is something not quite right with the way that gfortran is set up in Travis but I'm not sure exactly what that is.
