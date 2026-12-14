# 9339: Better message for NameError in lambdify

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#9339](https://github.com/sympy/sympy/issues/9339) |
| **State** | open |
| **Labels** | `Could Close`, `Easy to Fix`, `utilities.lambdify` |
| **Opened** | 2015-04-23 |
| **Updated** | 2026-09-26 |

## Body

It was asked on SO.
http://stackoverflow.com/questions/29830963/sympy-substitute-function-into-expression

```
In [58]: t = Symbol('t', real=True)

In [59]: f1
Out[59]: 
⎡             d                      ⎤
⎢             ──(sin(t))             ⎥
⎢             dt                     ⎥
⎢────────────────────────────────────⎥
⎢     _______________________________⎥
⎢    ╱             2               2 ⎥
⎢   ╱  │d         │    │d         │  ⎥
⎢  ╱   │──(sin(t))│  + │──(cos(t))│  ⎥
⎢╲╱    │dt        │    │dt        │  ⎥
⎢                                    ⎥
⎢             d                      ⎥
⎢             ──(cos(t))             ⎥
⎢             dt                     ⎥
⎢────────────────────────────────────⎥
⎢     _______________________________⎥
⎢    ╱             2               2 ⎥
⎢   ╱  │d         │    │d         │  ⎥
⎢  ╱   │──(sin(t))│  + │──(cos(t))│  ⎥
⎣╲╱    │dt        │    │dt        │  ⎦

In [60]: f2 = lambdify(t, f1)

In [61]: f2(0.1)
---------------------------------------------------------------------------
NameError                                 Traceback (most recent call last)
<ipython-input-61-6b05e373a962> in <module>()
----> 1 f2(0.1)

/usr/local/lib/python2.7/dist-packages/numpy/__init__.pyc in <lambda>(_Dummy_17)

NameError: global name 'Derivative' is not defined
```

