# 14307: Not supported in C: Heaviside, DiracDelta

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#14307](https://github.com/sympy/sympy/issues/14307) |
| **State** | open |
| **Labels** | `printing` |
| **Opened** | 2018-02-22 |
| **Updated** | 2018-02-25 |

## Body

Hi,

When generating code using ccode, sympy does not translate the Heaviside and DiracDelta function, but instead inserts a comment in code:
```
// Not supported in C:
// Heaviside
```
FWIW, a C translation might look like this:

```
static inline double Heaviside (double x) { return x < 0 ? 0 : x > 0 ? 1 : 0.5; }
static inline double DiracDelta (double x) { return x == 0 ? +INFINITY : 0; }
```

