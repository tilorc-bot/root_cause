# 2733: hang on elliptic integral

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#2733](https://github.com/sympy/sympy/issues/2733) |
| **State** | open |
| **Labels** | `Performance`, `integrals` |
| **Opened** | 2014-01-06 |
| **Updated** | 2021-11-19 |

## Body

- Version: 
  Python 2.7.3 (default, Apr 10 2012, 23:31:26) [MSC v.1500 32 bit (Intel)]
  sympy.**version**   '0.7.4.1'
- reproduce:
  from sympy import *
  x = var("x")
  integrate(sqrt(1 - 5_sin(x)_*2))
- what happened:
  hang, can't solve the integral for 5 minutes
- what expected;
  elliptic integral ( http://www.wolframalpha.com/input/?i=integrate%28sqrt%281+-+5*sin%28x%29**2%29%29 )
  or honest surrender without hang
  
  of course, elliptic integral answer is preferred :)

