# 13014: Solve: sort unknows for beter results

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#13014](https://github.com/sympy/sympy/issues/13014) |
| **State** | open |
| **Labels** | `solvers`, `solvers.solve` |
| **Opened** | 2017-07-20 |
| **Updated** | 2020-03-08 |

## Body

I am working in Sympy for my doctorate. Many system of equations are solved by other cas like maple but not sympy, I note, most of then could be solved by simple Solve if we just sort variables in optimal order.

A simple example, a first equation on these systems usually is like:

```PYTHON
solve(a*q-3*c)
```

gives me

```PYTHON
[{a: 3*c/q}]
```

I'ts correct, but once I use that in next equation, it's not sovled because of unknows in fractions. If instead of this, the solution was written for c, it is:

```PYTHON
[{c : a*q/3}]
```

I have no unknows, this way next equation is solved easily.

Could we work in a method for optimal sorting unknows for solve?
