# 17032: Subs in Derivatives give incorrect results

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#17032](https://github.com/sympy/sympy/issues/17032) |
| **State** | open |
| **Labels** | `core` |
| **Opened** | 2019-06-14 |
| **Updated** | 2019-06-15 |

## Body

I have an expression containing symbols and derivatives parsed from text input which amounts to something like `Derivative(y * sin(x), x)`, where `y` is supposed to be a function of `x` but is a plain Symbol object due to the limitations of parsing.

In SymPy 1.1 and prior, it was possible to use the `.subs(...)` method to replace a Symbol with a Function and then get the expected result of performing the derivative:
```python
>>> from sympy import Function, Derivative, sin, __version__
>>> from sympy.abc import x, y
>>> from sympy.abc import x, y
>>> __version__
'1.1'
>>>
>>> Fy = Function('Fy')(x)
>>>
>>> d1 = Derivative(Fy * sin(x), x)  # This is what we'd expect as result of substitution,
>>> d2 = Derivative(y * sin(x), x).subs(y, Fy)  # try starting with Symbol, sub in Function.
>>>
>>> d1 == d2
True
>>>
>>> d1
Derivative(Fy(x)*sin(x), x)
>>> d2
Derivative(Fy(x)*sin(x), x)
>>> d2.doit()
Fy(x)*cos(x) + sin(x)*Derivative(Fy(x), x)  # Correctly performed differentiation!
```
where `Fy` is used for clarity to mean `y(x)`.

In SymPy 1.2 onwards, this is no longer possible, and it is not possible to correctly simplify this derivative:
```python
>>> from sympy import Function, Derivative, sin, __version__
>>> from sympy.abc import x, y
>>> __version__
'1.4'
>>>
>>> Fy = Function('Fy')(x)
>>>
>>> d1 = Derivative(Fy * sin(x), x)  # This is what we expect to get after sub,
>>> d2 = Derivative(y * sin(x), x).subs(y, Fy)  # try starting with Symbol, sub in Function.
>>>
>>> d1 == d2
False
>>>
>>> d1
Derivative(Fy(x)*sin(x), x)
>>> d2
Subs(Derivative(y*sin(x), x), y, Fy(x))
>>> d2.doit()
Fy(x)*cos(x)  # What happened to the product rule?
```
The substitution happens _after_ the `Derivative.doit()` call.
There is no way from outside SymPy to ensure it does the substitution before the derivative when calling `.doit()` since that method does as much as it can, recursively. The result is then incorrect. In fact, when you call `.doit()` on the outer `Subs` it explicitly simplifies anything arguments first; unlike some classes you cannot pass `deep=False` as a hint for `Subs` to prevent this.

A workaround exists by iterating through every `Derivative` object in the expression and performing the substitution on `args[0]` and rebuilding the `Derivative` (but that won't work well for nested derivatives).

If the outer `Subs` contains variables in any inner `Derivative`, then should it not perform the substitution _before_ simplifying the inner value? Or can `Subs` support the `deep=False` hint that e.g. `Derivative` supports in the `.doit()` method?
I couldn't quite track the regression down to a specific commit, because I don't quite understand all the behaviour under the hood; but it seems to be unaffected by, and unrelated to, the recent changes to how `Derivative` and `Subs` work together.

