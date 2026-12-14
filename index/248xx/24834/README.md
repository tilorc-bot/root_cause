# 24834: Preferring negative exponents

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#24834](https://github.com/sympy/sympy/issues/24834) |
| **State** | open |
| **Labels** | `RFC`, `strategies` |
| **Opened** | 2023-03-03 |
| **Updated** | 2023-04-27 |

## Body

There are several fields where negative exponents are preferrable. Fort example,

```(s**2*exp(2*s) + 4*exp(s) - 4)*exp(-2*s)/(s*(s**2 + 1))```

is the Laplace transform from the Wester tests Y5 and Y6; the expression 

```(s**2 + 4*exp(-s) - 4*exp(-2*s))/(s*(s**2 + 1))```

would be much simpler to read.  Under the z transform, the delayed integrator would be easy to read as

```z**(-1)/(1-z**(-1))```

but will immediately be written as

```1/(z*(1 - 1/z))```

I suggest that we make it somehow possible that sympy can be told "please prefer negative exponents". Where is the proper place to do this? And how could it be done?
