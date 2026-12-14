# 10243: Run the examples during automated testing or at release

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#10243](https://github.com/sympy/sympy/issues/10243) |
| **State** | open |
| **Labels** | `Easy to Fix` |
| **Opened** | 2015-12-11 |
| **Updated** | 2016-08-10 |

## Body

Right now `examples/advanced/autowrap_ufuncify` doesn't run with the development version of SymPy because of backwards incompatible API changes, see #10234. We should figure out how to run these on Travis or simply before each release.

