# 12131: Trivial integral gives complicated RootSum answer

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#12131](https://github.com/sympy/sympy/issues/12131) |
| **State** | open |
| **Labels** | `integrals` |
| **Opened** | 2017-02-05 |
| **Updated** | 2019-03-12 |

## Body

This:
`integrate(exp(x) / (1 + exp(2*x)), x)`

... should result in `atan(exp(x))`, and manual integration indeed gives this result (substitute `u=exp(x)` to get `1/(u^2+1)`). However, the "normal" integration method gives a very complicated answer involving `RootSum`.

(Tested in Sympy Gamma and the Live Shell)
