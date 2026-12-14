# 15438: Integrate indefinite hang

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#15438](https://github.com/sympy/sympy/issues/15438) |
| **State** | open |
| **Labels** | `integrals` |
| **Opened** | 2018-10-29 |
| **Updated** | 2019-01-24 |

## Body

Whilst attempting to use the sympy integrate function, upon trying to use the integrate function on an expression of the form: 

```
exp(I*w)*exp(I*w*z)*exp(I*w*sqrt(z))*besselj(0,w*sqrt(z))
```

the function seems to reach an indefinite hang. I know from Mathematica that the function can be integrated relatively quickly, and upon testing I know that sympy can easily integrate any of the individual components it is simply the combination that proves troublesome.
