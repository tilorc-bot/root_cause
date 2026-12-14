# 26889: Some warnings printed during docs build

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#26889](https://github.com/sympy/sympy/issues/26889) |
| **State** | open |
| **Labels** | `Documentation`, `physics.continuum_mechanics` |
| **Opened** | 2024-07-31 |
| **Updated** | 2026-07-10 |

## Body

The following warnings are printed when building the docs

```
/Users/aaronmeurer/Documents/Python/sympy/sympy/sympy/physics/continuum_mechanics/beam.py:2553: UserWarning: Please, note that this schematic view might not be in agreement with the sign convention used by the Beam class for load-related computations, because it was not possible to determine the sign (hence, the direction) of the following loads:
* Point load -P2 located at 40
* Moment M located at 15
* Point load P1 located at 10
* Moment -M located at 30

  warnings.warn(warning_head + warning_body)
/Users/aaronmeurer/miniconda3/lib/python3.11/importlib/__init__.py:126: SymPyDeprecationWarning:

The sympy.testing.randtest submodule is deprecated. Use sympy.core.random instead.

See https://docs.sympy.org/latest/explanation/active-deprecations.html#deprecated-sympy-testing-randtest
for details.

This has been deprecated since SymPy version 1.10. It
will be removed in a future version of SymPy.

  return _bootstrap._gcd_import(name[level:], package, level)
```

It doesn't cause the build to fail, but it would be better if the docs build did not print any warnings. 
