# 13608: Integral that should have closed form is not evaluating

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#13608](https://github.com/sympy/sympy/issues/13608) |
| **State** | open |
| **Labels** | `integrals` |
| **Opened** | 2017-11-15 |
| **Updated** | 2019-02-28 |

## Body

I have an integral of the form:
t / sy.sqrt( A*t**2 + B*t + C ),

where:
t = sy.symbols('t', real=True, positive=True) 
A,B,C = sy.symbols('A B C', real=True)

when I try to integrate in sympy, it does not evaluate; when I integrate in wolfram alpha, it does. I am writing code in Jupyter Notebook at http://localhost:8888/notebooks/meeting3.ipynb
