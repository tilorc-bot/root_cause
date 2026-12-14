# 24509: refactor utilities/lambdify.py to access useful features

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#24509](https://github.com/sympy/sympy/issues/24509) |
| **State** | open |
| **Labels** | `utilities.lambdify` |
| **Opened** | 2023-01-12 |
| **Updated** | 2023-06-04 |

## Body

Currently `utilities/lambdify.py` contains useful features that are not usable outside of `lambdify`. E.g. the `_EvaluatorPrinter` is able to substitute arguments that would not print as valid python identifiers with dummies (and modifies the body of the function it is printing to also use these dummies). This would also be useful in generic code generation and not only in lambdify.

Lambdify also contains some mappings/translations for certain printers. I think either these are out of date, or they should really be in the printers (I can't think of a reason why you'd want a sympy class that's only printable in lambdify but not elsewhere). I'm assuming these are leftovers from a time where the printers were not as capable, but maybe I am wrong. (one of these mapping dicts is used by evalf, but I don't think lambdify itself actually needs it)

Lambdify extracts the namespace from printers with `module_imports`. This would also be useful to have for when you are doing something similar to lambdify but that is not compatible (e.g. more complicated algorithms made with `codegen.ast`).

I'm sure there are other useful features. It would be nice to have these available as documented public functions. It's not clear to me if such a refactor would result in unwanted slow downs.

 
