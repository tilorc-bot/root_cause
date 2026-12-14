# 19269: Subs of custom class for Custom Printing Method

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#19269](https://github.com/sympy/sympy/issues/19269) |
| **State** | open |
| **Labels** | `printing.latex` |
| **Opened** | 2020-05-07 |
| **Updated** | 2020-05-25 |

## Body

```
>>> latex(exp(x + y + z))
'e^{x + y + z}'
```
I need that:
```
>>> latex(exp(x + y + z))
'e^{\\left( x + y + z \\right)}'
```
I did this like [here](https://docs.sympy.org/latest/modules/printing.html#example-of-custom-printing-method)
```
>>> class ExpOp(exp):
>>>     def _latex(self, printer=None):
>>>         a = [printer.doprint(i) for i in self.args][0]
>>>         return r"e^{\left( %s \right)}" % a

>>> a = exp(2*pi*I*k/3-atan(4)*I/3)
>>> a = a.subs(exp, ExpOp)
>>> print(latex(a))
e^{\left( \frac{2 i \pi k}{3} - \frac{i \operatorname{atan}{\left(4 \right)}}{3} \right)}
```
Good! But if i have this:
```
>>> a = 2 * exp(2*pi*I*k/3-atan(4)*I/3)
>>> a = a.subs(exp, ExpOp)
>>> print(latex(a))
2 e^{\frac{2 i \pi k}{3} - \frac{i \operatorname{atan}{\left(4 \right)}}{3}}
```
Where is brackets? Interesting this:
```
>>> a.replace(exp, ExpOp, map=True)
(2*exp(2*I*pi*k/3 - I*atan(4)/3), {exp(2*I*pi*k/3 - I*atan(4)/3): ExpOp(2*I*pi*k/3 - I*atan(4)/3)})
```
I tried with replace (type->type, type->func, func->func) and xreplace too.
How i can replace `exp` to my custom class `ExpOp`?
