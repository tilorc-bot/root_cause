# 27700: physics.quantum: Evaluating inner products in complex expressions

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#27700](https://github.com/sympy/sympy/issues/27700) |
| **State** | open |
| **Labels** | `physics.quantum` |
| **Opened** | 2025-03-06 |
| **Updated** | 2025-12-20 |

## Body

Is there a way of telling sympy how to evaluate inner products?

Here is an example of what I'm trying to achieve. This example used to work, but got broken in one of the recent changes to how inner and outer products get created:

```python
from sympy.physics.quantum import Ket, Operator, Dagger

psi = Ket(1)                             # |1>
P = psi*Dagger(psi)                      # |1><1|
u = Operator("U")

product = u*P*Dagger(u)                  # U|1><1|U*
matrix_element = Dagger(psi)*product*psi # <1|U|1><1|U*|1>

evaluated = matrix_element.subs(Dagger(psi)*u*psi, 1)
evaluated = evaluated.subs(Dagger(psi)*Dagger(u)*psi, 1)

print(evaluated) # expect: 1, but get: <1|U|1><1|U*|1>
```

Here I end up with an expression like `<1|U|1><1|U*|1>` and want to tell sympy that the inner products `<1|U|1>` and `<1|U*|1>` evaluate to a given scalar. 
In the past this used to work, because `psi*Dagger(psi)` did not create an `OuterProduct` object automatically. Now this doesn't work anymore since the final expression is of type "`Bra*Operator*OuterProduct*Operator*ket`", so indeed the expression I'm trying to replace (which is of type `Bra*Operator*Ket`) doesn't appear.

What is the intended way of evaluating such expressions?

I have also tried replacing `P = psi*Dagger(psi)` by `P = Mul(psi, Dagger(psi), evaluate=False)` in an attempt to prevent the creation of the `OuterProduct` object, but this didn't do anything.

