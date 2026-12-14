# 28212: Domain matrix fails to find nullspace when domain is `EXRAW`

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#28212](https://github.com/sympy/sympy/issues/28212) |
| **State** | open |
| **Labels** | `domainmatrix`, `matrices`, `polys` |
| **Opened** | 2025-07-04 |
| **Updated** | 2025-07-04 |

## Body

Here is the failed code.
```
>>> M
Matrix([
[sqrt(2), pi],
[sqrt(3),  E]])
>>> val = sorted(M.eigenvals().keys(),key=default_sort_key)[0]
>>> val
sqrt(2)/2 + E/2 + sqrt(-2*sqrt(2)*E + 2 + exp(2) + 4*sqrt(3)*pi)/2
>>> (M - val*eye(M.rows)).to_DM(extension=True)
DomainMatrix({0: {0: -sqrt(-2*sqrt(2)*E + 2 + exp(2) + 4*sqrt(3)*pi)/2 - E/2 + sqrt(2)/2, 1: pi}, 1: {1: -sqrt(-2*sqrt(2)*E + 2 + exp(2) + 4*sqrt(3)*pi)/2 - sqrt(2)/2 + E/2, 0: sqrt(3)}}, (2, 2), EXRAW)
>>> (M - val*eye(M.rows)).to_DM(extension=True).nullspace()
TypeError: cannot determine truth value of Relational: -sqrt(3)*pi + (-sqrt(-2*sqrt(2)*E + 2 + exp(2) + 4*sqrt(3)*pi)/2 - sqrt(2)/2 + E/2)*(-sqrt(-2*sqrt(2)*E + 2 + exp(2) + 4*sqrt(3)*pi)/2 - E/2 + sqrt(2)/2) < 0
```
