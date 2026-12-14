# 28527: all_roots() is slow over domain ZZ

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#28527](https://github.com/sympy/sympy/issues/28527) |
| **State** | open |
| **Labels** | `Performance`, `polys` |
| **Opened** | 2025-11-01 |
| **Updated** | 2025-11-02 |

## Body

```
M = randMatrix(15)

%time eigs = M.charpoly().all_roots()

CPU times: total: 11.4 s
Wall time: 16 s
```
I don’t know why it’s this much slower. 

Due to this issue, in gh-28432 I directly used CRootOf to build the eigenvalues, since the roots cannot be expressed via radicals due to the matrix size.

See the difference.
```
%time roots = M.eigenvals()

CPU times: total: 78.1 ms
Wall time: 202 ms
```

