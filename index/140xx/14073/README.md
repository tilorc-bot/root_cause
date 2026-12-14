# 14073: Why is division sometimes implemented using exponentiation?

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#14073](https://github.com/sympy/sympy/issues/14073) |
| **State** | open |
| **Labels** | `codegen` |
| **Opened** | 2018-02-04 |
| **Updated** | 2018-02-05 |

## Body

I'm trying to combine SymPy with NumPy, creating an expression with SymPy and substituting with a NumPy array.

I use division and arithmetical logic in my expression. The arithmetical logic is to help it work with NumPy. Combining the two makes SymPy turn

    2/(10 + (x<1))

into

    2*(10 + (x < 1))**(-1)

Calling `lambdify(x, ex)(5)`, I get this error from NumPy:

    Integers to negative integer powers are not allowed.

The conversion to exponentiation creates a minor sore point between the two. I can fix it for myself by forcing an inexact type, but the way to do so depends on the exact expression.
- `2/(10 + (x<1))`: Change the constant to `10.`.
- `2/(x + (x<1))`: Change the call to `lambdify(x, ex)(5.)`.
- `2/(z + (x<1))` (where z is a local variable holding an int): Make `z` a float.
- `2/(z + (x<1))` (where z is a local variable holding an `ndarray`): Call `z.astype(float)`.
- `2/(z + (x<1))` (where z is another symbol): Actually, if we pass `lambdify(x, ex)(arange(10))`, then SymPy raises a TypeError, with the message, "BooleanAtom not allowed in this context." It may be related to #13427.

The situation is less than ideal. In my case, there are multiple local variables in the denominator, and I want to allow any of them to be a float, an array, or a symbol. Non-operations such as +0. and *1. will be removed by SymPy, so I can't use that, either.

Should this be considered a deficiency in SymPy and/or NumPy?
