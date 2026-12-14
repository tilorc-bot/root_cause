# 29881: [RFC] Speed up `import sympy` with PEP 810 lazy imports

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#29881](https://github.com/sympy/sympy/issues/29881) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2026-06-15 |
| **Updated** | 2026-06-15 |

## Body

[PEP 810](https://peps.python.org/pep-0810/) (explicit lazy imports, CPython 3.15+) lets a module defer imports via a `__lazy_modules__` declaration. On older Pythons the attribute is ignored, so adding it is compatible.

Adding `__lazy_modules__` to `sympy/__init__.py` and the subpackage `__init__`s alone is not enough to reduce import times. Constructions like `evalf`'s dispatch-table and some circular imports require a bit of extra work. A branch with a possible implementation is https://github.com/eendebakpt/sympy/pull/1/changes. With this a plain `import sympy` drops from 419 to 96 loaded submodules.

There are many choices in how to add lazy imports (and working around some constructions resulting in eager imports. Feedback on which direction to go is appreciated

**Benchmarks**


Benchmarks for various use cases.

| workload (after `import sympy`) | baseline: modules / ms | lazy: modules / ms | faster |
|---|---|---|---|
| *(nothing — plain import)*        | 419 / 180 |  96 /  57 | 68% |
| `Symbol('x')`                     | 419 / 180 |  96 /  56 | 69% |
| `(x + 2*y + 3*z)**2 + x*y`        | 435 / 194 | 134 /  84 | 57% |
| `str(x**2 + 1)`                   | 435 / 188 | 149 /  90 | 52% |
| `(x**2 - 1).subs(x, 3)`           | 435 / 189 | 230 / 114 | 40% |
| `latex(x**2 + 1)`                 | 435 / 189 | 210 / 111 | 41% |
| `diff(x**4 + x, x)`               | 437 / 192 | 272 / 130 | 32% |
| `sin(x).diff(x)`                  | 420 / 175 | 270 / 124 | 29% |
| `solve(x**2 - 1, x)`              | 437 / 198 | 324 / 157 | 21% |
| `integrate((1/tan(x))**10, x)`    | 440 / 216 | 327 / 163 | 25% |
| `expand((1 + x + y + z)**20)`     | 435 / 480 | 230 / 411 | 14% |

Light/typical use sees the biggest win; heavier symbolic computation still benefits because it touches fewer subsystems than a full eager import. Notably, plain-text `str()` no longer drags in every printer (latex/mathml/pretty/…).

## Notes

- Steady-state computation is unaffected: deferred modules load once on first
  use, and repeated calls are identical to before.
- `from sympy import *` still works and the public API (`__all__` and the
  resolved type of every exported name) is unchanged.


