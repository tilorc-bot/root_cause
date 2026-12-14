# 17427: integral_steps gets broken after being called several times.

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#17427](https://github.com/sympy/sympy/issues/17427) |
| **State** | open |
| **Labels** | `integrals.manualintegrate` |
| **Opened** | 2019-08-15 |
| **Updated** | 2019-08-18 |

## Body

I just noticed that calling the `integral_steps` function several times breaks it:

```
In [1]: from sympy import * 

In [2]: from sympy.integrals.manualintegrate import integral_steps

In [3]: x = S('x')

In [4]: f = exp(x)*sin(x)

In [5]: integral_steps(f,x)                                                                                                                                                         
Out[5]: CyclicPartsRule(parts_rules=[PartsRule(u=sin(x), dv=exp(x), v_step=ExpRule(base=E, exp=x, context=exp(x), symbol=x), second_step=None, context=None, symbol=None), PartsRule(u=cos(x), dv=exp(x), v_step=ExpRule(base=E, exp=x, context=exp(x), symbol=x), second_step=None, context=None, symbol=None)], coefficient=-1, context=exp(x)*sin(x), symbol=x)

In [6]: integral_steps(f,x) 
Out[6]: CyclicPartsRule(parts_rules=[PartsRule(u=sin(x), dv=exp(x), v_step=ExpRule(base=E, exp=x, context=exp(x), symbol=x), second_step=None, context=None, symbol=None), PartsRule(u=cos(x), dv=exp(x), v_step=ExpRule(base=E, exp=x, context=exp(x), symbol=x), second_step=None, context=None, symbol=None)], coefficient=-1, context=exp(x)*sin(x), symbol=x)

In [7]: integral_steps(f,x)
Out[7]: CyclicPartsRule(parts_rules=[PartsRule(u=sin(x), dv=exp(x), v_step=ExpRule(base=E, exp=x, context=exp(x), symbol=x), second_step=None, context=None, symbol=None), PartsRule(u=cos(x), dv=exp(x), v_step=ExpRule(base=E, exp=x, context=exp(x), symbol=x), second_step=None, context=None, symbol=None)], coefficient=-1, context=exp(x)*sin(x), symbol=x)

In [8]: integral_steps(f,x)
Out[8]: DontKnowRule(context=exp(x)*sin(x), symbol=x)
```
