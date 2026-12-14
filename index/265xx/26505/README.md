# 26505: AttributeError: 'NoneType' object has no attribute 'primitive' calling integrate in sympy 1.12

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#26505](https://github.com/sympy/sympy/issues/26505) |
| **State** | open |
| **Labels** | `Testing`, `integrals` |
| **Opened** | 2024-04-15 |
| **Updated** | 2024-04-17 |

## Body

I do not know if this is known or reported before. Feel free to close if so.

I see number  of exceptions AttributeError: 'NoneType' object has no attribute 'primitive'. Here is just one example out of many


```
from sympy import *
x,e,d=symbols('x e d')
integrand="ln(-2*x*(d*e**(1/2)/(-d)**(1/2)-e*x)/(e*x**2+d))/(e*x**2+d)"
integrate( sympify(integrand), x)

```

gives

```
raceback (most recent call last):
  File "<stdin>", line 1, in <module>
  File "/usr/lib/python3.11/site-packages/sympy/integrals/integrals.py", line 1567, in integrate
    return integral.doit(**doit_flags)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/usr/lib/python3.11/site-packages/sympy/integrals/integrals.py", line 612, in doit
    antideriv = self._eval_integral(
                ^^^^^^^^^^^^^^^^^^^^
  File "/usr/lib/python3.11/site-packages/sympy/integrals/integrals.py", line 967, in _eval_integral
    return NonElementaryIntegral(f, x).doit(risch=False)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/usr/lib/python3.11/site-packages/sympy/integrals/integrals.py", line 612, in doit
    antideriv = self._eval_integral(
                ^^^^^^^^^^^^^^^^^^^^
  File "/usr/lib/python3.11/site-packages/sympy/integrals/integrals.py", line 1084, in _eval_integral
    h = heurisch_wrapper(g, x, hints=[])
        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/usr/lib/python3.11/site-packages/sympy/integrals/heurisch.py", line 143, in heurisch_wrapper
    res = heurisch(f, x, rewrite, hints, mappings, retries, degree_offset,
          ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/usr/lib/python3.11/site-packages/sympy/integrals/heurisch.py", line 585, in heurisch
    u_split = _splitter(denom)
              ^^^^^^^^^^^^^^^^
  File "/usr/lib/python3.11/site-packages/sympy/integrals/heurisch.py", line 563, in _splitter
    q_split = _splitter(cancel(q / s))
              ^^^^^^^^^^^^^^^^^^^^^^^^
  File "/usr/lib/python3.11/site-packages/sympy/integrals/heurisch.py", line 551, in _splitter
    c, q = p.as_poly(y).primitive()
           ^^^^^^^^^^^^^^^^^^^^^^
AttributeError: 'NoneType' object has no attribute 'primitive'


```

Version info

```
>>> import sympy
>>> sympy.__version__
'1.12'

>python --version
Python 3.11.8
>

```
For reference the anti derivative should be

```
integrand =  Log[-2*x*(d*e^(1/2)/(-d)^(1/2) - e*x)/(e*x^2 + d)]/(e*x^2 + d)
Integrate[integrand,x]

(1/(4 Sqrt[-d] Sqrt[e]))(-2 Log[(Sqrt[e] x)/Sqrt[-d]] Log[Sqrt[-d]-Sqrt[e] x]+Log[Sqrt[-d]-Sqrt[e] x]^2+2 Log[(d Sqrt[e] x)/(-d)^(3/2)] Log[Sqrt[-d]+Sqrt[e] x]-2 Log[Sqrt[-d]+Sqrt[e] x] Log[(d+Sqrt[-d] Sqrt[e] x)/(2 d)]+2 Log[Sqrt[-d]-Sqrt[e] x] Log[(2 (Sqrt[-d] Sqrt[e] x+e x^2))/(d+e x^2)]-2 Log[Sqrt[-d]+Sqrt[e] x] Log[(2 (Sqrt[-d] Sqrt[e] x+e x^2))/(d+e x^2)]+2 PolyLog[2,1+(Sqrt[e] x)/Sqrt[-d]]-2 PolyLog[2,(d-Sqrt[-d] Sqrt[e] x)/(2 d)]-2 PolyLog[2,1+(d Sqrt[e] x)/(-d)^(3/2)])

```


