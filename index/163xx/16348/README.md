# 16348: convert any type of complex expression to regular form

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#16348](https://github.com/sympy/sympy/issues/16348) |
| **State** | open |
| **Labels** | `functions` |
| **Opened** | 2019-03-20 |
| **Updated** | 2019-03-22 |

## Body

Is there any possibility to provide a series of function which can convert any form of complex expression in to some typical forms (like Cartesian form or Polar form ) ?

For example:

Replace helloxxx to correct function name.

```python3
>>> sympy.hellocart('I^I')
 exp(-pi/2)
>>> sympy.hellopol('I^I') 
 exp(-pi/2)
# they are the same if the result is real number
```

```python3
>>> sympy.hellocart('I^(1/2)') 
 sqrt(2)/4+sqrt(2)/4*I
>>> sympy.hellopol('I^(1/2)')
 exp(pi/4*I)
```
