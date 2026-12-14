# 22935: Periodicity of trigonometric expression incorrect .

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#22935](https://github.com/sympy/sympy/issues/22935) |
| **State** | open |
| **Labels** | `calculus` |
| **Opened** | 2022-01-27 |
| **Updated** | 2024-03-18 |

## Body

The period of powers of sin(x) and cos(x) should vary with the power n and should not always return 2*pi .

```
>>> x=Symbol('x')
>>> n=Symbol('n',integer = true , positive = true)
>>> periodicity(sin(x),x)
2*pi
>>> periodicity(sin(x)**n,x)
2*pi
>>> periodicity((cos(x)**2),x)
2*pi
```
When power n is even the period should be pi itself .

Is this a legit issue ? If I am not missing something here, I would like this to be corrected. 
