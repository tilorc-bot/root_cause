# 24025: Integral hangs in heurisch due to iter_monomials

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#24025](https://github.com/sympy/sympy/issues/24025) |
| **State** | open |
| **Labels** | `Performance`, `integrals`, `integrals.heurisch` |
| **Opened** | 2022-09-06 |
| **Updated** | 2026-12-09 |

## Body

This integral hangs:
```python
Integral(t*exp(2*t)*log(t)/(t**2*exp(2*t) + 1) + (t**2*exp(t)*log(t)/(t**2*exp(2*t) + 1) + t*log(t)*atan(t*exp(t)) + sqrt(t*exp(t)*log(t))*exp(-t)*acos(exp(t)*log(t))/2 - sqrt(t*exp(t)*log(t))*log(t)/sqrt(-exp(2*t)*log(t)**2 + 1))*exp(t) + exp(t)*log(t)*atan(t*exp(t)) + sqrt(t*exp(t)*log(t))*acos(exp(t)*log(t))/(2*t) + (t*exp(t)*atan(t*exp(t)) + sqrt(t*exp(t)*log(t))*acos(exp(t)*log(t))/(2*log(t)) - sqrt(t*exp(t)*log(t))*exp(t)/sqrt(-exp(2*t)*log(t)**2 + 1))/t, (t, 1, 5))
```
Interrupting in the debugger I see this:
```
> /home/oscar/current/sympy/sympy.git/sympy/integrals/heurisch.py(618)heurisch()
    616 
    617     if A > 1 and B > 1:
--> 618         monoms = tuple(ordered(itermonomials(V, A + B - 1 + degree_offset)))
    619     else:
    620         monoms = tuple(ordered(itermonomials(V, A + B + degree_offset)))

ipdb> p V
[_x0, _x1, _x2, _x3, _x4, _x5, _x6, _x7, _x8, _x9, _x10]
ipdb> p A + B - 1 + degree_offset
18
```
I'm not sure exactly why `monoms` is needed here but `itermonomials` here will return a huge list. We're asking for all monomials of total degree 18 in 11 generators. Let's see what this might look like:
```python
In [7]: len(list(itermonomials(symbols('x:3'), 18)))
Out[7]: 1330

In [8]: len(list(itermonomials(symbols('x:4'), 18)))
Out[8]: 7315

In [9]: len(list(itermonomials(symbols('x:5'), 18)))
Out[9]: 33649

In [10]: len(list(itermonomials(symbols('x:6'), 18)))
Out[10]: 134596
```
Clearly with 11 symbols this is going to be enormous so this operation shouldn't even be attempted.

The code in question is here:
https://github.com/sympy/sympy/blob/45dcb6cae616eca10ca6df1a874d6aed25bc1fb4/sympy/integrals/heurisch.py#L618
