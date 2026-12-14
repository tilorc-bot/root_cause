# 20091: trigsimp unable to finish simplification

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#20091](https://github.com/sympy/sympy/issues/20091) |
| **State** | open |
| **Labels** | `simplify` |
| **Opened** | 2020-09-16 |
| **Updated** | 2023-01-22 |

## Body

I tried this expression below in the Live SymPy version. 

[https://live.sympy.org/](url)

` trigsimp ( diff  ( (1/5) * sin(x)**(-5) * cos(x)**(-5) +   (2/3) * sin(x)**(-5) * cos(x)**(-3) +   (16/3) * sin(x)**(-5) * cos(x)**(-1) -   (32/5) * sin(x)**(-5) * cos(x)**(+1) -   (32*4/15) * sin(x)**(-3) * cos(x)**(+1) -   (32*8/15) * sin(x)**(-1) * cos(x)**(+1) )  ) `

(Formatted example)

```python3
x = Symbol('x')
trigsimp(
    diff(
        Rational(1, 5)*sin(x)**(-5)*cos(x)**(-5) +
        Rational(2, 3)*sin(x)**(-5)*cos(x)**(-3) +
        Rational(16, 3)*sin(x)**(-5)*cos(x)**(-1) -
        Rational(32, 5)*sin(x)**(-5)*cos(x)**(+1) -
        Rational(32*4, 15)*sin(x)**(-3)*cos(x)**(+1) -
        Rational(32*8, 15)*sin(x)**(-1)*cos(x)**(+1)
    ),
)
```

This gets simplified to some point but SymPy is unable to finish the simplification. 
The final simplified version should be  

`1 / ( sin(x)**6 * cos(x)**6 )`  






