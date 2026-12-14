# 23283: interval arithmetic failure

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#23283](https://github.com/sympy/sympy/issues/23283) |
| **State** | open |
| **Labels** | `utilities.lambdify` |
| **Opened** | 2022-03-24 |
| **Updated** | 2022-04-03 |

## Body

Hi, does the sympy can not handle mpmath interval variable with different lower bound and upper bound? here is a demo 

```python

  def f(x):
          expr0 = x[0] * 2
          expr1 = x[1] + x[0] * 2
          return sy.Matrix([expr0, expr1])

  var = sy.symbols("x:2")
  f = f(var)
  num_f = sy.lambdify([var], f, "mpmath")
  a = mm.iv.matrix(2, 1)
  a[0] = mm.mpi(-1, 1)
  a[1] = mm.mpi(2)
  print(a)
  print(num_f(a))
```
This demo throw out an error once I set variable a with different lower bound and upper bound but works well while they are the same? does this the limitation of sympy now? or is something wrong with the code?

the error be like:

```
raise ValueError("can only create mpf from zero-width interval")
E               ValueError: can only create mpf from zero-width interval
```

because I need to pass interval as a variable to do some computation, do I need to write my own fundamental operations for interval arithmetic then pass it as a dict for numerical calling as sympy document suggest?

any suggestion would be helpful :)
