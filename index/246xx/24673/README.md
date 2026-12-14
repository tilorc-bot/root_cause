# 24673: Recursion error when lambdifying an expression with 108k operations

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#24673](https://github.com/sympy/sympy/issues/24673) |
| **State** | open |
| **Labels** | `utilities.lambdify` |
| **Opened** | 2023-02-06 |
| **Updated** | 2023-02-14 |

## Body

I was trying to make a contrived long expression to demonstrate lambdify evaluation speeds and wrote:

```python
import sympy as sm
print(sm.__version__)

a, b, c, x, y, z = sm.symbols('a, b, c, x, y, z')
expr1 = a*x**2 + a*x**5 + b*sm.sqrt(y) + b*y**4 + c*z + c*(x - y - z)**3
expr2 = c*x**2 + a*x**5 + b*sm.sqrt(y) + b*y**4 + c*z + c*(x - y - z)**3
expr3 = ((expr1*expr2)**3).expand()
eval_expr3 = sm.lambdify((a, b, c, x, y, z), expr3)
```

This gives me a RecursionError:

```
Python 3.7.12 | packaged by conda-forge | (default, Oct 26 2021, 06:08:21) 
Type 'copyright', 'credits' or 'license' for more information
IPython 7.33.0 -- An enhanced Interactive Python. Type '?' for help.

In [1]: run recursion_limit_test.py
1.10.1
---------------------------------------------------------------------------
RecursionError                            Traceback (most recent call last)
~/recursion_limit_test.py in <module>
      6 expr2 = c*x**2 + a*x**5 + b*sm.sqrt(y) + b*y**4 + c*z + c*(x - y - z)**3
      7 expr3 = ((expr1*expr2)**3).expand()
----> 8 eval_expr3 = sm.lambdify((a, b, c, x, y, z), expr3)

~/miniconda/envs/sympy1.10/lib/python3.7/site-packages/sympy/utilities/lambdify.py in lambdify(args, expr, modules, printer, use_imps, dummify, cse)
    898     filename = '<lambdifygenerated-%s>' % _lambdify_generated_counter
    899     _lambdify_generated_counter += 1
--> 900     c = compile(funcstr, filename, 'exec')
    901     exec(c, namespace, funclocals)
    902     # mtime has to be None or else linecache.checkcache will remove it

RecursionError: maximum recursion depth exceeded during compilation
```

This surprised me because lambdify regularly handles expressions of millions of operations. My only guess at the moment is that I've created an invalid expression, but I'm not seeing it. Any idea what I'm doing wrong? Or if this is a bug in SymPy?

More here: https://github.com/moorepants/learn-multibody-dynamics/issues/121

Edit:

String length of the expression:

```
In [2]: len(str(expr3))
Out[2]: 320622
```
