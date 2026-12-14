# 20526: get_contraction_structure is incorrect for Pow expressions

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#20526](https://github.com/sympy/sympy/issues/20526) |
| **State** | open |
| **Labels** | `tensor` |
| **Opened** | 2020-12-02 |
| **Updated** | 2020-12-12 |

## Body

```
i=Idx('i')
x=IndexedBase('x')
get_contraction_structure(x[i]*x[i])
```
output:`{None: {x[i]**2}}`
expect: `{(i,): {x[i]**2}}`
