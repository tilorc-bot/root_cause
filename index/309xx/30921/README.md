# 30921: `Poly.count_roots()` constructs expensive Sturm sequences before rejecting unsupported domains

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#30921](https://github.com/sympy/sympy/issues/30921) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2026-11-01 |
| **Updated** | 2026-11-06 |

## Body

Howdy! 👋 🤠 I have been burning tokens porting SymPy to Rust and have come across a few things that I think are worth contributing upstream.

This one is a relatively straightforward performance optimization: checking whether an operation is supported before doing expensive preparatory work.

```python
from sympy import Poly, symbols

x, a, b, c = symbols("x a b c")
p = Poly(x**7 + a*x**3 + b*x**2 + c, x)
p.count_roots()
```

On master (`8e682d837b`), this took about 25.5 seconds before raising:

```text
DomainError: sign variation counting not supported over ZZ(a,b,c)
```

It constructs a Sturm sequence before checking whether sign-variation counting supports the coefficient domain. That domain check could reject the operation immediately.

This could be fixed with a literal one-liner in `dup_count_real_roots`, before constructing the Sturm sequence:

```python
dup_sign_variations([], K)
```

But using an empty-list calculation as a capability check is not very readable, so I am preparing a PR that extracts the domain validation from `dup_sign_variations` into a helper shared with `dup_count_real_roots`.

With that change applied to the same master commit, the example raises the same `DomainError` in under 1 ms. It does not add support for counting roots of parameterized polynomials; it just avoids expensive work for an unsupported operation.

Environment: Python 3.14.0, macOS arm64, SymPy ground types: `python`.

Related: #23605 reported expensive Sturm construction through an older integration path. Its integration reproducer no longer reaches root counting on current master, and benchmarking showed no measurable impact from this patch. The direct `Poly.count_roots()` example above still exhibits the inefficiency.

AI disclosure: I have been extensively using Opus 5.5 and Sol 6.1 via Pi.
