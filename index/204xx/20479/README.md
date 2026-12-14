# 20479: No proper way to recurse in evalf

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#20479](https://github.com/sympy/sympy/issues/20479) |
| **State** | open |
| **Labels** | `core.evalf` |
| **Opened** | 2020-11-24 |
| **Updated** | 2022-08-31 |

## Body

The problem is that in the FiniteSet case evalf recurses to the args like this:
https://github.com/sympy/sympy/blob/b3cae120dad022dd83e338df69c45f60dd95efd9/sympy/sets/sets.py#L1886-L1887

Since that calls `_evalf` the call will go through to `_eval_evalf` which in the case of an `Add` means `AssocOp._eval_evalf`:
https://github.com/sympy/sympy/blob/b3cae120dad022dd83e338df69c45f60dd95efd9/sympy/core/operations.py#L354

However calling `x.evalf()` leads to `evalf(x, ...)` where the `evalf` function is the internal function here:
https://github.com/sympy/sympy/blob/b3cae120dad022dd83e338df69c45f60dd95efd9/sympy/core/evalf.py#L1321

The dispatches through the table to call `evalf_add`:
https://github.com/sympy/sympy/blob/b3cae120dad022dd83e338df69c45f60dd95efd9/sympy/core/evalf.py#L519

The `evalf_add` function has a special handler to ensure accuracy in the face of cancellation.

It seems that when recursing down the args in an evalf call the function to use should be `evalf(x, ...)` (as is done in the internal routines in the evalf module). The alternatives are all problematic:
1) The `x.evalf()` method takes the wrong kind of precision and is the public method.
2) The `x._evalf()` method just called `x._eval_evalf` and handles a `None` return. Perhaps this method isn't needed at all.
3) The `x._eval_evalf` method bypasses the table so it won't e.g. lead to `evalf_add`.

However the `evalf(x, ...)` function also isn't suitable for recursion from `x._eval_evalf` because the `_eval_evalf` method doesn't receive the arguments that should be passed to `evalf(x, ...)`. The `_eval_evalf` method is clearly the way for non-core classes to implement `evalf` but there does not seem to be a proper way for such a method to recurse to its args.

This all seems like a bit of a mess to me and indeed usage around the codebase of `.evalf`, `._evalf` and `._eval_evalf` is inconsistent.

_Originally posted by @oscarbenjamin in https://github.com/sympy/sympy/issues/20379#issuecomment-730563821_
