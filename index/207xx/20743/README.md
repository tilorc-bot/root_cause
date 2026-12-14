# 20743: Make MatchPy a dependency of SymPy on pip/conda

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#20743](https://github.com/sympy/sympy/issues/20743) |
| **State** | open |
| **Labels** | `external` |
| **Opened** | 2021-01-05 |
| **Updated** | 2022-06-27 |

## Body

MatchPy could become the default pattern matching library for SymPy.

The only GPL'd dependency in MatchPy was removed in https://github.com/HPAC/matchpy/pull/64

MatchPy only supports Python 3.6+, which was a problem until a year ago. Since we dropped Python 3.5 support, we can now make MatchPy a hard dependency.

I've also suggested that the unit test framework in MatchPy be extended to test SymPy's pattern matcher. This can be done as soon as a new release of SymPy is out.

So, what about making MatchPy a pip/conda dependency of SymPy?
