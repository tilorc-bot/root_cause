# 27572: Remove calls to `as_real_imag` in new assumptions

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#27572](https://github.com/sympy/sympy/issues/27572) |
| **State** | open |
| **Labels** | `assumptions` |
| **Opened** | 2025-02-08 |
| **Updated** | 2025-03-05 |

## Body


`as_real_imag` is used several times in the new assumptions:
- https://github.com/search?q=repo%3Asympy%2Fsympy+as_real_imag+path%3Asympy%2Fassumptions&type=code

Yet, it can be a very expensive function. Calls to old assumption such as `.is_real` may be preferable. 

---

We should not expect all queries to resolve. If there is something less invasive than `as_real_imag` that can handle simple cases that is fine. There could for example be a `Pow` handler for when the base is `I` that handles some cases of determining that the number is imaginary.

I'm not sure exactly how this works with the new assumptions but in the old assumptions when you add a handler like this then it can be triggered as part of all sorts of seemingly unrelated queries e.g. `e.is_zero` ends up calling `e._eval_is_imaginary()` because if the latter returns `True` then the original query can resolve to `False`. Then someone spends a lot of time trying to perfect the `is_imaginary` handler but makes everything else like `is_zero` slower as a result.

Using `as_real_imag()` can be arbitrarily expensive e.g. `(sin(1 + I)**100).as_real_imag()`.

_Originally posted by @oscarbenjamin in https://github.com/sympy/sympy/pull/27549#discussion_r1941148902_
            
