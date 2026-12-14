# 6995: sum of three-phase cos^2 or cos^4 do not simplify to 3/2 and 9/8, respectively

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#6995](https://github.com/sympy/sympy/issues/6995) |
| **State** | open |
| **Labels** | `Enhancement`, `imported`, `simplify` |
| **Opened** | 2013-06-16 |
| **Updated** | 2021-11-19 |

## Body

```
These are simple trig identities:

>>> theta=symbols('theta')
>>> k=1
>>> simplify(cos(theta)**k + cos(theta+2*pi/3)**k + cos(theta+4*pi/3)**k)
0
# hurray

>>> k=2
>>> simplify(cos(theta)**k + cos(theta+2*pi/3)**k + cos(theta+4*pi/3)**k)
sin(theta + pi/6)**2 + cos(theta)**2 + cos(theta + pi/3)**2
# this should be 3/2

>>> k=4
>>> simplify(cos(theta)**k + cos(theta+2*pi/3)**k + cos(theta+4*pi/3)**k)
sin(theta + pi/6)**4 + cos(theta)**4 + cos(theta + pi/3)**4
# this should be 9/8

see: http://www.wolframalpha.com/input/?i=cos%28x%29%5E2+%2B+cos%28x%2B2*pi%2F3%29%5E2+%2B+cos%28x%2B4*pi%2F3%29%5E2 http://www.wolframalpha.com/input/?i=cos%28x%29%5E4+%2B+cos%28x%2B2*pi%2F3%29%5E4+%2B+cos%28x%2B4*pi%2F3%29%5E4 I have no idea how hard it is for symbolic algebra + simplification to work, but it's pretty easy to simplify these by hand, when you substitute sin(theta)**2 or cos(theta)**2 with a double-angle identity.
```

Original issue for #6995: http://code.google.com/p/sympy/issues/detail?id=3896
Original author: https://code.google.com/u/114209091380292283109/

