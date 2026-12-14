# 21842: Expr.match fails for unevaluated expressions

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#21842](https://github.com/sympy/sympy/issues/21842) |
| **State** | open |
| **Labels** | `core` |
| **Opened** | 2021-08-08 |
| **Updated** | 2021-08-08 |

## Body

From SO:
https://stackoverflow.com/questions/68702235/need-help-understanding-weird-replace-behaviour/68705358#68705358

Pattern matching like this works fine:
```python
In [10]: k = Symbol('k')
    ...: a = Wild('a')
    ...: b = Wild('b')

In [11]: (sin(1)**2).match(sin(a)*sin(b))
Out[11]: {a: 1, b: 1}
```
However this fails:
```python
In [12]: (binomial(k, 1, evaluate=False)**2).match(binomial(k, a)*binomial(k, b))
```
If we make our own new binomial class it works:
```python
In [13]: class Binomial(Function):
    ...:     pass
    ...: 

In [14]: (Binomial(k, 1, evaluate=False)**2).match(Binomial(k, a)*Binomial(k, b))
Out[14]: {a: 1, b: 1}
```
The problem is that `binomial(k, 1, evaluate=False)` is an unevaluated object that does not satisfy the func-args invariant:
```python
In [15]: expr = binomial(k, 1, evaluate=False)

In [16]: expr
Out[16]: 
⎛k⎞
⎜ ⎟
⎝1⎠

In [17]: expr.func(*expr.args)
Out[17]: k

In [18]: expr.func(*expr.args) == expr
Out[18]: False
```
When an object does not satisfy the func-args invariant any attempt to rebuild the object will evaluate to something else e.g.:
```python
In [24]: expr
Out[24]: 
⎛k⎞
⎜ ⎟
⎝1⎠

In [25]: expr.xreplace({k:t})
Out[25]: t

In [26]: expr.subs(k, t)
Out[26]: t
```
In this case it is the call to `xreplace` here that triggers evaluation:
https://github.com/sympy/sympy/blob/8daad340791cc41707cc1b2b989ce4a9b6c15e75/sympy/core/operations.py#L280

It is not safe to use `xreplace` in that way (really I think that's a bug in xreplace #9925, #17280) but until that is fixed it is not safe to use `xreplace` in the way that the `match` code does so it should be changed to use something else.
