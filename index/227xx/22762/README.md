# 22762: Simplifying expression with complex exponent

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#22762](https://github.com/sympy/sympy/issues/22762) |
| **State** | open |
| **Labels** | `simplify` |
| **Opened** | 2021-12-29 |
| **Updated** | 2021-12-29 |

## Body

Abnormal result with SymPy running under most recent Anaconda distribution with Spyder 5.1.5, IPython 7.29.0
Sorry about '*' not printing here -- I'm a newbie: 

```
>>>  print(simplify(2*exp(I*Rational(3,10)*pi)))
2*(-1)**(3/10)
```

Also:

```
>>>  print(simplify(2*exp(I*3*pi/10)))
2*(-1)**(3/10)
```

Compare with

```
>>>  print(simplify(exp(I*Rational(3,10)*pi)))
exp(3*I*pi/10)

>>>  print(simplify(exp(I*3*pi/10)))
exp(3*I*pi/10)
```

Edit: make the `*` show.
