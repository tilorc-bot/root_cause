# 20294: lambdify('scipy') should automatically include NumPy

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#20294](https://github.com/sympy/sympy/issues/20294) |
| **State** | open |
| **Labels** | `Documentation`, `utilities.lambdify` |
| **Opened** | 2020-10-19 |
| **Updated** | 2021-09-17 |

## Body

lambdify(modules='scipy') should be a shorthand for what is currently `lambdify(modules=['numpy', 'scipy'])`. The issue is that scipy contains several functions that are also in NumPy, but as deprecated wrappers (for example, `logical_and`, see https://github.com/sympy/sympy/issues/20292. I think any time someone wants to use SciPy in lambdify they will also want to use NumPy as well, so I don't see any issues with doing this.
