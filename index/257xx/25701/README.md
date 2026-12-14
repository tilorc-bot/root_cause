# 25701: TypeError on Eq(2*sign(x + 3)/(5*Abs(x + 3)**(3/5)), 0)

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#25701](https://github.com/sympy/sympy/issues/25701) |
| **State** | open |
| **Labels** | `core.relational` |
| **Opened** | 2023-09-19 |
| **Updated** | 2023-09-21 |

## Body

```python
from sympy import Symbol, Eq, sign, Abs, Rational

x = Symbol('x', real=True)

eq = Eq(2*sign(x + 3)/(5*Abs(x + 3)**Rational(3, 5)), 0)

eq.simplify()

```

Result:
```
Traceback (most recent call last):
  File "/home/satels/workenv/krcore/lib/python3.10/site-packages/IPython/core/interactiveshell.py", line 3508, in run_code
    exec(code_obj, self.user_global_ns, self.user_ns)
  File "<ipython-input-1-2fbb666c6791>", line 7, in <module>
    eq.simplify()
  File "/home/satels/workenv/krcore/lib/python3.10/site-packages/sympy/core/basic.py", line 1853, in simplify
    return simplify(self, **kwargs)
  File "/home/satels/workenv/krcore/lib/python3.10/site-packages/sympy/simplify/simplify.py", line 601, in simplify
    return _eval_simplify(**kwargs)
  File "/home/satels/workenv/krcore/lib/python3.10/site-packages/sympy/core/relational.py", line 692, in _eval_simplify
    e.rewrite(Add, evaluate=False), x)
  File "/home/satels/workenv/krcore/lib/python3.10/site-packages/sympy/core/basic.py", line 1981, in rewrite
    return self._rewrite(pattern, rule, method, **hints)
  File "/home/satels/workenv/krcore/lib/python3.10/site-packages/sympy/core/basic.py", line 1986, in _rewrite
    args = [a._rewrite(pattern, rule, method, **hints)
  File "/home/satels/workenv/krcore/lib/python3.10/site-packages/sympy/core/basic.py", line 1986, in <listcomp>
    args = [a._rewrite(pattern, rule, method, **hints)
  File "/home/satels/workenv/krcore/lib/python3.10/site-packages/sympy/core/basic.py", line 1986, in _rewrite
    args = [a._rewrite(pattern, rule, method, **hints)
  File "/home/satels/workenv/krcore/lib/python3.10/site-packages/sympy/core/basic.py", line 1986, in <listcomp>
    args = [a._rewrite(pattern, rule, method, **hints)
  File "/home/satels/workenv/krcore/lib/python3.10/site-packages/sympy/core/basic.py", line 2000, in _rewrite
    return self.func(*args)
  File "/home/satels/workenv/krcore/lib/python3.10/site-packages/sympy/functions/elementary/piecewise.py", line 33, in __new__
    raise TypeError(filldedent('''
TypeError: 
Second argument must be a Boolean, not `Add`
```
