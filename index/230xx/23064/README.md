# 23064: plot_implicit is using the deprecated sympify() string fallback

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#23064](https://github.com/sympy/sympy/issues/23064) |
| **State** | open |
| **Labels** | `plotting` |
| **Opened** | 2022-02-11 |
| **Updated** | 2023-08-18 |

## Body

plot_implicit uses the deprecated string fallback in sympify(). Consider the following (this is run in https://github.com/sympy/sympy/pull/22900. The same warnings exist in master, just not as nice to read)

```
>>> plot_implicit(Eq(y, re(cos(x) + I*sin(x))))
/Users/aaronmeurer/Documents/Python/sympy/sympy/./sympy/core/function.py:279: SymPyDeprecationWarning:

The string fallback in sympify() is deprecated.

To explicitly convert the string form of an object, use
sympify(str(obj)). To add define sympify behavior on custom
objects, use sympy.core.sympify.converter or define obj._sympy_
(see the sympify() docstring).

sympify() performed the string fallback resulting in the following string:

'[-5.000000, 5.000000]'

See https://docs.sympy.org/latest/explanation/active-deprecations.html#deprecated-sympify-string-fallback
for details.

This has been deprecated since SymPy version 1.6. It
will be removed in a future version of SymPy.

  args = list(map(sympify, args))
<stdin>:1: UserWarning: Adaptive meshing could not be applied to the expression. Using uniform meshing.
  plot_implicit(Eq(y, re(cos(x) + I*sin(x))))
<sympy.plotting.plot.Plot object at 0x1090bf3d0>
```

What happens is that plot implicit passes its interval math through experimental_lambdify(). When this fails, it is because some function tries to sympify the intervalmath function, resulting in sympify doing the string fallback. sympify thinks the string is a list (which it obviously isn't; another good reason why the string fallback is a bad idea IMO). plot_implicit then checks for this by looking for the inevitable AttributeError that comes from trying to use a list in an expression, and does a fallback https://github.com/sympy/sympy/blob/2c9c12dfbb708fa27d95165415b05a23e5d4d0e8/sympy/plotting/plot_implicit.py#L81-L100

This whole thing was masked by a test up until https://github.com/sympy/sympy/pull/22900 because the only code that triggered it was in a `warns` decorator, which up until that PR masked unrelated warnings. In https://github.com/sympy/sympy/pull/22900 I have moved the test to an XFAIL test. 

I'm not sure how to fix this. This seems to be pretty heavily tied to the poor design of interval math and experimental_lambdify.

CC @Davide-sd @ThePauliPrinciple 
