# 25720: allow rewrite of `atrig(trig(x))` to Piecewise or allow handling of parameterized expressions

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#25720](https://github.com/sympy/sympy/issues/25720) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2023-09-22 |
| **Updated** | 2023-09-22 |

## Body

Motivated by the inability to replace `acos(sin(t))` with `pi/2 - t` in , it would be nice to have the ability to rewrite such expressions in terms of Piecewise, e.g.
```python
>> acos(sin(x)).rewrite(Piecewise)
Piecewise(
(-x + pi/2 + 2*pi*k, And(x >= -pi+2*pi*k, x < pi/2 + 2*pi*k)),
(x - pi/2 + 2*pi*k, And(x>=pi/2+2*pi*k, x<pi/2 + pi + 2*pi*k)))
>>> _.subs(k,0).subs(x,1)
-1 + pi/2
```
The problem with this is that the introduced `k` should be a Dummy, but then accessing it is difficult. Perhaps we need a Parameterized class which stores the variables introduced as well as the expression.
```
>> Param(pi/2 + Dummy('n')*pi, Dummy('n'))
>>_.subs(_.p[0], 1)
3*pi/2
```
We could fake this with Subs by adding a method `period`
```
>>> n = Dummy('n'); s = Subs(pi/2 + n*pi, n, n); s
Subs(_n*pi + pi/2, _n, _n)
```
Doing `doit` will bury the Dummy in the expression, but doing `period(1)` will do
```python
def period(self, k, v=None):
    e, x, V = list(self.args)
    assert len(V) == 1 or v is not None
    v = v or 0
    assert v < len(V) or -v <= len(V)
    ek = e.xreplace(x[v], k)
    x.pop(v)
    V.pop(v)
    if not V:
        return ek
    return self.func(ek, x, V)

>>> period(s, 1)
3*pi/2
```
Another possibility would be to require that parameters are matched by name and then the v index is not necessary. So `s.period(k=1)` would look for paremter named k and set the value to 1. Note: `Dummy('k').name == 'k'`
