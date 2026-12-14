# 17446: Universal quantification in sympy.logic

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#17446](https://github.com/sympy/sympy/issues/17446) |
| **State** | open |
| **Labels** | `logic`, `logic.algorithms` |
| **Opened** | 2019-08-18 |
| **Updated** | 2025-06-23 |

## Body

Using [sympy.logic](https://docs.sympy.org/latest/modules/logic.html), I am trying to solve some first-order logic formulas that include universal quantifiers:

    ∀x(person(x) → mammal(x)) ∧ person(y).

But its documentation only describes propositional logic formulas, like this one:

    from sympy.logic.inference import satisfiable
    from sympy.abc import x, y
    print(satisfiable(x >> y))

Is it possible to solve universally-quantified boolean formulas with sympy.logic? Is there any way to define logical predicates, like the ones that appear here?
