# 19563: Should we use pydocstyle to check the style of docstrings?

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#19563](https://github.com/sympy/sympy/issues/19563) |
| **State** | open |
| **Labels** | `Documentation` |
| **Opened** | 2020-06-15 |
| **Updated** | 2020-06-16 |

## Body

I think it would be good to have automatic checking of docstrings. Currently flake8 will check doctests but not the rest of the docstring.

I just tried `pydocstyle` in the algebras module and got the output show below. I tend to agree with the complaints apart from D105 (I'm not sure why methods like `__add__` should need docstrings). There are stricter checkers that enforce e.g. the numpydoc style but perhaps something like this could be a first step.

Should we fix these warning and use pydocstyle to enforce style for docstrings?
```console
$ pydocstyle sympy/algebras/
sympy/algebras/quaternion.py:1 at module level:
        D100: Missing docstring in public module
sympy/algebras/quaternion.py:15 in public class `Quaternion`:
        D204: 1 blank line required after class docstring (found 0)
sympy/algebras/quaternion.py:15 in public class `Quaternion`:
        D205: 1 blank line required between summary line and description (found 0)
sympy/algebras/quaternion.py:44 in public method `__new__`:
        D102: Missing docstring in public method
sympy/algebras/quaternion.py:62 in public method `a`:
        D102: Missing docstring in public method
sympy/algebras/quaternion.py:66 in public method `b`:
        D102: Missing docstring in public method
sympy/algebras/quaternion.py:70 in public method `c`:
        D102: Missing docstring in public method
sympy/algebras/quaternion.py:74 in public method `d`:
        D102: Missing docstring in public method
sympy/algebras/quaternion.py:78 in public method `real_field`:
        D102: Missing docstring in public method
sympy/algebras/quaternion.py:83 in public method `from_axis_angle`:
        D401: First line should be in imperative mood (perhaps 'Return', not 'Returns')
sympy/algebras/quaternion.py:122 in public method `from_rotation_matrix`:
        D202: No blank lines allowed after function docstring (found 1)
sympy/algebras/quaternion.py:122 in public method `from_rotation_matrix`:
        D205: 1 blank line required between summary line and description (found 0)
sympy/algebras/quaternion.py:122 in public method `from_rotation_matrix`:
        D400: First line should end with a period (not 'd')
sympy/algebras/quaternion.py:122 in public method `from_rotation_matrix`:
        D401: First line should be in imperative mood (perhaps 'Return', not 'Returns')
sympy/algebras/quaternion.py:164 in public method `__add__`:
        D105: Missing docstring in magic method
sympy/algebras/quaternion.py:167 in public method `__radd__`:
        D105: Missing docstring in magic method
sympy/algebras/quaternion.py:170 in public method `__sub__`:
        D105: Missing docstring in magic method
sympy/algebras/quaternion.py:173 in public method `__mul__`:
        D105: Missing docstring in magic method
sympy/algebras/quaternion.py:176 in public method `__rmul__`:
        D105: Missing docstring in magic method
sympy/algebras/quaternion.py:179 in public method `__pow__`:
        D105: Missing docstring in magic method
sympy/algebras/quaternion.py:182 in public method `__neg__`:
        D105: Missing docstring in magic method
sympy/algebras/quaternion.py:185 in public method `__truediv__`:
        D105: Missing docstring in magic method
sympy/algebras/quaternion.py:190 in public method `__rtruediv__`:
        D105: Missing docstring in magic method
sympy/algebras/quaternion.py:198 in public method `diff`:
        D102: Missing docstring in public method
sympy/algebras/quaternion.py:203 in public method `add`:
        D401: First line should be in imperative mood (perhaps 'Add', not 'Adds')
sympy/algebras/quaternion.py:299 in private method `_generic_mul`:
        D401: First line should be in imperative mood; try rephrasing (found 'Generic')
sympy/algebras/quaternion.py:371 in private method `_eval_conjugate`:
        D401: First line should be in imperative mood (perhaps 'Return', not 'Returns')
sympy/algebras/quaternion.py:376 in public method `norm`:
        D401: First line should be in imperative mood (perhaps 'Return', not 'Returns')
sympy/algebras/quaternion.py:383 in public method `normalize`:
        D401: First line should be in imperative mood (perhaps 'Return', not 'Returns')
sympy/algebras/quaternion.py:388 in public method `inverse`:
        D401: First line should be in imperative mood (perhaps 'Return', not 'Returns')
sympy/algebras/quaternion.py:395 in public method `pow`:
        D401: First line should be in imperative mood (perhaps 'Find', not 'Finds')
sympy/algebras/quaternion.py:441 in public method `exp`:
        D401: First line should be in imperative mood (perhaps 'Return', not 'Returns')
sympy/algebras/quaternion.py:472 in private method `_ln`:
        D401: First line should be in imperative mood (perhaps 'Return', not 'Returns')
sympy/algebras/quaternion.py:472 in private method `_ln`:
        D402: First line should not be the function's "signature"
sympy/algebras/quaternion.py:498 in public method `pow_cos_sin`:
        D401: First line should be in imperative mood (perhaps 'Compute', not 'Computes')
sympy/algebras/quaternion.py:533 in public method `integrate`:
        D401: First line should be in imperative mood (perhaps 'Compute', not 'Computes')
sympy/algebras/quaternion.py:567 in public method `rotate_point`:
        D401: First line should be in imperative mood (perhaps 'Return', not 'Returns')
sympy/algebras/quaternion.py:611 in public method `to_axis_angle`:
        D400: First line should end with a period (not 'n')
sympy/algebras/quaternion.py:611 in public method `to_axis_angle`:
        D401: First line should be in imperative mood (perhaps 'Return', not 'Returns')
sympy/algebras/quaternion.py:651 in public method `to_rotation_matrix`:
        D202: No blank lines allowed after function docstring (found 1)
sympy/algebras/quaternion.py:651 in public method `to_rotation_matrix`:
        D205: 1 blank line required between summary line and description (found 0)
sympy/algebras/quaternion.py:651 in public method `to_rotation_matrix`:
        D400: First line should end with a period (not 'n')
sympy/algebras/quaternion.py:651 in public method `to_rotation_matrix`:
        D401: First line should be in imperative mood (perhaps 'Return', not 'Returns')
sympy/algebras/__init__.py:1 at module level:
        D104: Missing docstring in public package
sympy/algebras/tests/__init__.py:1 at module level:
        D104: Missing docstring in public package
```
