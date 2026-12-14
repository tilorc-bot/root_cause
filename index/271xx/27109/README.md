# 27109: Series expansion of erf() fails

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#27109](https://github.com/sympy/sympy/issues/27109) |
| **State** | open |
| **Labels** | `series` |
| **Opened** | 2024-09-24 |
| **Updated** | 2024-10-14 |

## Body

I ran into the following problem with version 1.13.1 and 1.13.3. I did not other check other version.

Consider the following code:

```python
import sympy

x = sympy.symbols("x", positive=True)

f1 = sympy.erf(x)
print(f1)
s1 = sympy.series(f1, x, x0=sympy.oo, n=3)
print(s1)

f2 = 2*sympy.erf(x)
print(f2)
s2 = sympy.series(f2, x, x0=sympy.oo, n=3)
print(s2)
````

For the first part it outputs
```python
erf(x)
-(1/x + O(x**(-3), (x, oo)))*exp(-x**2)/sqrt(pi) + 1
```
which is reasonable. But for the second part it outputs
```python
2*erf(x)
Traceback (most recent call last):
  File ".local/lib/python3.11/site-packages/sympy/core/expr.py", line 2994, in series
    s = self.subs(x, cdir/x).series(x, n=n, dir='+', cdir=1)
        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File ".local/lib/python3.11/site-packages/sympy/core/expr.py", line 3023, in series
    s1 = self._eval_nseries(x, n=n, logx=logx, cdir=cdir)
         ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File ".local/lib/python3.11/site-packages/sympy/core/mul.py", line 1997, in _eval_nseries
    ords3 = [coeff_exp(term, x) for term in fac]
            ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File ".local/lib/python3.11/site-packages/sympy/core/mul.py", line 1997, in <listcomp>
    ords3 = [coeff_exp(term, x) for term in fac]
             ^^^^^^^^^^^^^^^^^^
  File ".local/lib/python3.11/site-packages/sympy/core/mul.py", line 1953, in coeff_exp
    lt = term.leadterm(x)
         ^^^^^^^^^^^^^^^^
  File ".local/lib/python3.11/site-packages/sympy/core/expr.py", line 3527, in leadterm
    l = self.as_leading_term(x, logx=logx, cdir=cdir)
        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File ".local/lib/python3.11/site-packages/sympy/core/cache.py", line 72, in wrapper
    retval = cfunc(*args, **kwargs)
             ^^^^^^^^^^^^^^^^^^^^^^
  File ".local/lib/python3.11/site-packages/sympy/core/expr.py", line 3490, in as_leading_term
    obj = self._eval_as_leading_term(x, logx=logx, cdir=cdir)
          ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File ".local/lib/python3.11/site-packages/sympy/core/mul.py", line 2036, in _eval_as_leading_term
    return self.func(*[t.as_leading_term(x, logx=logx, cdir=cdir) for t in self.args])
                      ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File ".local/lib/python3.11/site-packages/sympy/core/mul.py", line 2036, in <listcomp>
    return self.func(*[t.as_leading_term(x, logx=logx, cdir=cdir) for t in self.args])
                       ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File ".local/lib/python3.11/site-packages/sympy/core/cache.py", line 72, in wrapper
    retval = cfunc(*args, **kwargs)
             ^^^^^^^^^^^^^^^^^^^^^^
  File ".local/lib/python3.11/site-packages/sympy/core/expr.py", line 3490, in as_leading_term
    obj = self._eval_as_leading_term(x, logx=logx, cdir=cdir)
          ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File ".local/lib/python3.11/site-packages/sympy/core/mul.py", line 2036, in _eval_as_leading_term
    return self.func(*[t.as_leading_term(x, logx=logx, cdir=cdir) for t in self.args])
                      ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File ".local/lib/python3.11/site-packages/sympy/core/mul.py", line 2036, in <listcomp>
    return self.func(*[t.as_leading_term(x, logx=logx, cdir=cdir) for t in self.args])
                       ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File ".local/lib/python3.11/site-packages/sympy/core/cache.py", line 72, in wrapper
    retval = cfunc(*args, **kwargs)
             ^^^^^^^^^^^^^^^^^^^^^^
  File ".local/lib/python3.11/site-packages/sympy/core/expr.py", line 3490, in as_leading_term
    obj = self._eval_as_leading_term(x, logx=logx, cdir=cdir)
          ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File ".local/lib/python3.11/site-packages/sympy/functions/elementary/exponential.py", line 556, in _eval_as_leading_term
    raise PoleError("Cannot expand %s around 0" % (self))
sympy.core.function.PoleError: Cannot expand exp(-1/_k**2) around 0

```
instead of the expected
```python
-(2/x + O(x**(-3), (x, oo)))*exp(-x**2)/sqrt(pi) + 2
```
