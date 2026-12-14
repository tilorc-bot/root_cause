# 25487: Number theory functions should take factorization if available

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#25487](https://github.com/sympy/sympy/issues/25487) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2023-08-09 |
| **Updated** | 2023-08-11 |

## Body

For example, in `primitive_root` or `n_order`, it is possible phi(n) or even its factorization is known, such as if the number has a special form like p or p^2. Then this computation should not be repeated. 
