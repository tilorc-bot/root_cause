# 23490: Purpose of ArgumentIndexError

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#23490](https://github.com/sympy/sympy/issues/23490) |
| **State** | open |
| **Labels** | `core` |
| **Opened** | 2022-05-12 |
| **Updated** | 2022-06-22 |

## Body

In almost all function definitions in SymPy, in the `fdiff` method, they raise `ArgumentIndexError` when the index argument is invalid. For example, in `sinh.fdiff`:

https://github.com/sympy/sympy/blob/68c37df362e8585d72fc7ef490013bb8eff16e3e/sympy/functions/elementary/hyperbolic.py#L97-L104

However, in `Function._eval_derivative`, it appears that the only purpose of the exception is to signal that the derivative should be unevaluated:

https://github.com/sympy/sympy/blob/68c37df362e8585d72fc7ef490013bb8eff16e3e/sympy/core/function.py#L605-L619

So it seems to me that the whole exception is pointless when it used like in the example above, because `sinh.fdiff` would never be called with an argument index other than 1.

The only argument I can see for this is that `fdiff` might be considered a public method since it doesn't start with an underscore (personally I think this was a mistake). There are tests that the error is raised, but other than that, it doesn't seem to be actually used anywhere.

https://github.com/sympy/sympy/blob/68c37df362e8585d72fc7ef490013bb8eff16e3e/sympy/functions/elementary/tests/test_hyperbolic.py#L101-L103

Is it really necessary to raise this exception in every `fdiff`? If the derivative is defined for all arguments, shouldn't it be fine to assume that fdiff will never be called with an out of bounds index? And for derivatives that aren't defined, why not just use `None` as a signal for this, similar to `eval`?

The reason I am opening this issue is that I am writing a guide to writing custom functions at https://github.com/sympy/sympy/pull/23488 and I want to know if I should recommend that every `fdiff` raise this exception, or only those where the derivative wrt the given variable is undefined. 
