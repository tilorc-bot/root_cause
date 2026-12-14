# 17500: [Feature Request] allow a matrix to scalar multiply  a fraction in string

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#17500](https://github.com/sympy/sympy/issues/17500) |
| **State** | open |
| **Labels** | `Could Close`, `core.sympify` |
| **Opened** | 2019-08-24 |
| **Updated** | 2019-08-24 |

## Body

Often we need to multiply a matrix by a fraction. 
But now the matrices in sympy don't support to multiply a fraction in string format. Codes like:
`M * "1/2"`
or
`"1/2" * M`
will raise a type error.

It would be awesome if scalar multiply a string fraction is allowed
