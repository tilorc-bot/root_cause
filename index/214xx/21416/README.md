# 21416: Allowed assumptions poorly documented and missing validation of assumptions 

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#21416](https://github.com/sympy/sympy/issues/21416) |
| **State** | open |
| **Labels** | `Documentation`, `assumptions` |
| **Opened** | 2021-05-02 |
| **Updated** | 2021-05-19 |

## Body

The `Symbol` class allows one to specify assumptions. Assumptions are frequently needed in engineering and physics to express that certain variables are real and positive (e.g. mass of a particle). Which assumptions are understood by Sympy is not well documented and mistyping the assumptions does not cause an error, which is bad.

#### Documentation issues

1) Docstring of function `symbols`

The docstring mentions assumptions and shows `integer` and `real` in examples, but does not list all possible assumptions nor does it point to the place where such a list can be found (the latter would be better, the assumptions should be documented in the Symbol class, I suppose).

2) Docstring of class `Symbol`

The docstring mentions assumptions in the class docstring but does not list all possible assumptions. The docstring of `assumptions0` (why the `0` at the end?) also does not list all possible assumptions, they only appear by chance in the example code.

3) Searching for "assumption" in Sympy docs yields results, but not on first hit

When you search in the Sympy online docs for the string "assumption" you find these hits (in that order):

- https://docs.sympy.org/latest/modules/assumptions/index.html?highlight=assumption#module-sympy.assumptions
  The first hit is very confusing and not what one was searching for.
- https://docs.sympy.org/latest/modules/core.html?highlight=assumption#module-sympy.core.assumptions
  The second hit is finally listing all possible assumptions. This is what the user wants to see.
- https://docs.sympy.org/latest/modules/assumptions/index.html?highlight=assumption
  This is again a variation of the first hit and therefore not useful.

#### Validation issues

The class `Symbol` does not validate the assumptions. One can pass arbitrary arguments. The user is not informed about typos, this is bad.

```py
>>> from sympy import Symbol

>>> Symbol("x", real=True).assumptions0 # OK, real is a valid assumption
{'real': True, 'complex': True, 'imaginary': False, 'hermitian': True, 'infinite': False, 'finite': True, 'commutative': True, 'extended_real': True}
>>> Symbol("x", is_real=True).assumptions0 # BAD, is_real is not a valid assumption, this should raise an error
{'is_real': True, 'commutative': True}
```
