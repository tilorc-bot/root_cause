# 20449: Integrating Piecewise functions with simple trig

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#20449](https://github.com/sympy/sympy/issues/20449) |
| **State** | open |
| **Labels** | `integrals` |
| **Opened** | 2020-11-18 |
| **Updated** | 2020-11-20 |

## Body

The issue arises when integrating
`Max(0, sin(1)*sin(gamma) - 0.5*cos(1)*cos(gamma))`, 
The integration seems to take a very long time, however, using `evalf()` beforehand makes it much faster.
This gives `Max(0, 0.841470984807897*sin(gamma) - 0.27015115293407*cos(gamma))`.

Integrating this from 0 to 2*pi should give 1.767546394, but it actually gives 0. Only by changing the coefficients slightly allows it to work out the correct answer. It seems like some issue with the way sin(1) and cos(1) are being evaluated.
