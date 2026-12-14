# 23609: Using _eval methods instead of raw methods

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#23609](https://github.com/sympy/sympy/issues/23609) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2022-06-09 |
| **Updated** | 2022-07-05 |

## Body

I originally mentioned this at https://github.com/sympy/sympy/issues/18837#issuecomment-1150584512, but I want to open a new issue as it applies to more than just doit. Several methods are redefined on subclasses directly. The instances I have seen of this are `doit` and `as_real_imag`. There may also be other methods that I missed (I've only looked at methods on `Function`).

These methods really ought to be defined using `_eval_doit` and `_eval_as_real_imag`. The big difference is that with an `_eval` method, the base class `doit` would handle the recursion and the `deep` flag. That way, when each subclass defines `_eval_doit`, it only needs to define the behavior for its own class, and not handle recursively calling it on its args. This is better because right now, for a `doit` and `as_real_imag` method to be correct it needs to

- Recursively call `doit`/`as_real_imag` on its args.
- *Not* recursively call them if `deep=False`.
- Pass all `**hints` through the recursive call.

If any method fails to do this correctly, it will break any expressions lower in the expression tree. And though not complicated, it's annoying to reimplement this every single time. Finally, there's the potential for optimizations if only the top-level `doit` actually handles the recursion. 

I don't know if we can change this without deprecating reimplementing `doit`. They're both idempotent, so maybe it is possible.
