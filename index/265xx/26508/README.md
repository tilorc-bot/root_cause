# 26508: TypeError: Invalid comparison of non-real -I calling integrate in sympy 1.12

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#26508](https://github.com/sympy/sympy/issues/26508) |
| **State** | open |
| **Labels** | `integrals`, `integrals.risch` |
| **Opened** | 2024-04-15 |
| **Updated** | 2024-04-16 |

## Body

I do not know if this is known or reported before. Feel free to close if so.

I see number of exceptions  Invalid comparison of non-real -I 

Here is just one example

```
from sympy import *
x,A,B,d,c=symbols('x A B d c')
integrand="(A+B*tan(d*x+c))/tan(d*x+c)**(3/2)/(a+I*a*tan(d*x+c))**2"
integrate( sympify(integrand), x)

```

gives

```
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
  File "/usr/lib/python3.11/site-packages/sympy/integrals/integrals.py", line 1567, in integrate
    return integral.doit(**doit_flags)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/usr/lib/python3.11/site-packages/sympy/integrals/integrals.py", line 612, in doit
    antideriv = self._eval_integral(
                ^^^^^^^^^^^^^^^^^^^^
  File "/usr/lib/python3.11/site-packages/sympy/integrals/integrals.py", line 1107, in _eval_integral
    result = manualintegrate(g, x)
             ^^^^^^^^^^^^^^^^^^^^^
  File "/usr/lib/python3.11/site-packages/sympy/integrals/manualintegrate.py", line 2161, in manualintegrate
    result = integral_steps(f, var).eval()
             ^^^^^^^^^^^^^^^^^^^^^^
  File "/usr/lib/python3.11/site-packages/sympy/integrals/manualintegrate.py", line 2062, in integral_steps
    result = do_one(
             ^^^^^^^
  File "/usr/lib/python3.11/site-packages/sympy/strategies/core.py", line 108, in do_one_rl
    result = rl(expr)
             ^^^^^^^^
  File "/usr/lib/python3.11/site-packages/sympy/strategies/core.py", line 108, in do_one_rl
    result = rl(expr)
             ^^^^^^^^
  File "/usr/lib/python3.11/site-packages/sympy/strategies/core.py", line 87, in null_safe_rl
    result = rule(expr)
             ^^^^^^^^^^
  File "/usr/lib/python3.11/site-packages/sympy/integrals/manualintegrate.py", line 930, in _alternatives
    result = rule(integral)
             ^^^^^^^^^^^^^^
  File "/usr/lib/python3.11/site-packages/sympy/integrals/manualintegrate.py", line 1891, in substitution_rule
    subrule = integral_steps(substituted, u_var)
              ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/usr/lib/python3.11/site-packages/sympy/integrals/manualintegrate.py", line 2062, in integral_steps
    result = do_one(
             ^^^^^^^
  File "/usr/lib/python3.11/site-packages/sympy/strategies/core.py", line 108, in do_one_rl
    result = rl(expr)
             ^^^^^^^^
  File "/usr/lib/python3.11/site-packages/sympy/strategies/core.py", line 108, in do_one_rl
    result = rl(expr)
             ^^^^^^^^
  File "/usr/lib/python3.11/site-packages/sympy/strategies/core.py", line 87, in null_safe_rl
    result = rule(expr)
             ^^^^^^^^^^
  File "/usr/lib/python3.11/site-packages/sympy/integrals/manualintegrate.py", line 930, in _alternatives
    result = rule(integral)
             ^^^^^^^^^^^^^^
  File "/usr/lib/python3.11/site-packages/sympy/strategies/core.py", line 53, in conditioned_rl
    return rule(expr)
           ^^^^^^^^^^
  File "/usr/lib/python3.11/site-packages/sympy/integrals/manualintegrate.py", line 894, in _rewriter
    substep = integral_steps(rewritten, symbol)
              ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/usr/lib/python3.11/site-packages/sympy/integrals/manualintegrate.py", line 2062, in integral_steps
    result = do_one(
             ^^^^^^^
  File "/usr/lib/python3.11/site-packages/sympy/strategies/core.py", line 108, in do_one_rl
    result = rl(expr)
             ^^^^^^^^
  File "/usr/lib/python3.11/site-packages/sympy/strategies/core.py", line 87, in null_safe_rl
    result = rule(expr)
             ^^^^^^^^^^
  File "/usr/lib/python3.11/site-packages/sympy/strategies/core.py", line 122, in switch_rl
    return rl(expr)
           ^^^^^^^^
  File "/usr/lib/python3.11/site-packages/sympy/integrals/manualintegrate.py", line 1193, in add_rule
    results = [integral_steps(g, symbol)
              ^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/usr/lib/python3.11/site-packages/sympy/integrals/manualintegrate.py", line 1193, in <listcomp>
    results = [integral_steps(g, symbol)
               ^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/usr/lib/python3.11/site-packages/sympy/integrals/manualintegrate.py", line 2062, in integral_steps
    result = do_one(
             ^^^^^^^
  File "/usr/lib/python3.11/site-packages/sympy/strategies/core.py", line 108, in do_one_rl
    result = rl(expr)
             ^^^^^^^^
  File "/usr/lib/python3.11/site-packages/sympy/strategies/core.py", line 87, in null_safe_rl
    result = rule(expr)
             ^^^^^^^^^^
  File "/usr/lib/python3.11/site-packages/sympy/strategies/core.py", line 122, in switch_rl
    return rl(expr)
           ^^^^^^^^
  File "/usr/lib/python3.11/site-packages/sympy/strategies/core.py", line 108, in do_one_rl
    result = rl(expr)
             ^^^^^^^^
  File "/usr/lib/python3.11/site-packages/sympy/strategies/core.py", line 87, in null_safe_rl
    result = rule(expr)
             ^^^^^^^^^^
  File "/usr/lib/python3.11/site-packages/sympy/integrals/manualintegrate.py", line 1204, in mul_rule
    next_step = integral_steps(f, symbol)
                ^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/usr/lib/python3.11/site-packages/sympy/integrals/manualintegrate.py", line 2062, in integral_steps
    result = do_one(
             ^^^^^^^
  File "/usr/lib/python3.11/site-packages/sympy/strategies/core.py", line 108, in do_one_rl
    result = rl(expr)
             ^^^^^^^^
  File "/usr/lib/python3.11/site-packages/sympy/strategies/core.py", line 108, in do_one_rl
    result = rl(expr)
             ^^^^^^^^
  File "/usr/lib/python3.11/site-packages/sympy/strategies/core.py", line 87, in null_safe_rl
    result = rule(expr)
             ^^^^^^^^^^
  File "/usr/lib/python3.11/site-packages/sympy/integrals/manualintegrate.py", line 930, in _alternatives
    result = rule(integral)
             ^^^^^^^^^^^^^^
  File "/usr/lib/python3.11/site-packages/sympy/strategies/core.py", line 53, in conditioned_rl
    return rule(expr)
           ^^^^^^^^^^
  File "/usr/lib/python3.11/site-packages/sympy/integrals/manualintegrate.py", line 894, in _rewriter
    substep = integral_steps(rewritten, symbol)
              ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/usr/lib/python3.11/site-packages/sympy/integrals/manualintegrate.py", line 2062, in integral_steps
    result = do_one(
             ^^^^^^^
  File "/usr/lib/python3.11/site-packages/sympy/strategies/core.py", line 108, in do_one_rl
    result = rl(expr)
             ^^^^^^^^
  File "/usr/lib/python3.11/site-packages/sympy/strategies/core.py", line 108, in do_one_rl
    result = rl(expr)
             ^^^^^^^^
  File "/usr/lib/python3.11/site-packages/sympy/strategies/core.py", line 87, in null_safe_rl
    result = rule(expr)
             ^^^^^^^^^^
  File "/usr/lib/python3.11/site-packages/sympy/integrals/manualintegrate.py", line 930, in _alternatives
    result = rule(integral)
             ^^^^^^^^^^^^^^
  File "/usr/lib/python3.11/site-packages/sympy/integrals/manualintegrate.py", line 1891, in substitution_rule
    subrule = integral_steps(substituted, u_var)
              ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/usr/lib/python3.11/site-packages/sympy/integrals/manualintegrate.py", line 2062, in integral_steps
    result = do_one(
             ^^^^^^^
  File "/usr/lib/python3.11/site-packages/sympy/strategies/core.py", line 108, in do_one_rl
    result = rl(expr)
             ^^^^^^^^
  File "/usr/lib/python3.11/site-packages/sympy/strategies/core.py", line 108, in do_one_rl
    result = rl(expr)
             ^^^^^^^^
  File "/usr/lib/python3.11/site-packages/sympy/strategies/core.py", line 87, in null_safe_rl
    result = rule(expr)
             ^^^^^^^^^^
  File "/usr/lib/python3.11/site-packages/sympy/integrals/manualintegrate.py", line 930, in _alternatives
    result = rule(integral)
             ^^^^^^^^^^^^^^
  File "/usr/lib/python3.11/site-packages/sympy/strategies/core.py", line 53, in conditioned_rl
    return rule(expr)
           ^^^^^^^^^^
  File "/usr/lib/python3.11/site-packages/sympy/integrals/manualintegrate.py", line 894, in _rewriter
    substep = integral_steps(rewritten, symbol)
              ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/usr/lib/python3.11/site-packages/sympy/integrals/manualintegrate.py", line 2062, in integral_steps
    result = do_one(
             ^^^^^^^
  File "/usr/lib/python3.11/site-packages/sympy/strategies/core.py", line 108, in do_one_rl
    result = rl(expr)
             ^^^^^^^^
  File "/usr/lib/python3.11/site-packages/sympy/strategies/core.py", line 87, in null_safe_rl
    result = rule(expr)
             ^^^^^^^^^^
  File "/usr/lib/python3.11/site-packages/sympy/strategies/core.py", line 122, in switch_rl
    return rl(expr)
           ^^^^^^^^
  File "/usr/lib/python3.11/site-packages/sympy/integrals/manualintegrate.py", line 1193, in add_rule
    results = [integral_steps(g, symbol)
              ^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/usr/lib/python3.11/site-packages/sympy/integrals/manualintegrate.py", line 1193, in <listcomp>
    results = [integral_steps(g, symbol)
               ^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/usr/lib/python3.11/site-packages/sympy/integrals/manualintegrate.py", line 2062, in integral_steps
    result = do_one(
             ^^^^^^^
  File "/usr/lib/python3.11/site-packages/sympy/strategies/core.py", line 108, in do_one_rl
    result = rl(expr)
             ^^^^^^^^
  File "/usr/lib/python3.11/site-packages/sympy/strategies/core.py", line 87, in null_safe_rl
    result = rule(expr)
             ^^^^^^^^^^
  File "/usr/lib/python3.11/site-packages/sympy/strategies/core.py", line 122, in switch_rl
    return rl(expr)
           ^^^^^^^^
  File "/usr/lib/python3.11/site-packages/sympy/strategies/core.py", line 108, in do_one_rl
    result = rl(expr)
             ^^^^^^^^
  File "/usr/lib/python3.11/site-packages/sympy/strategies/core.py", line 87, in null_safe_rl
    result = rule(expr)
             ^^^^^^^^^^
  File "/usr/lib/python3.11/site-packages/sympy/integrals/manualintegrate.py", line 1204, in mul_rule
    next_step = integral_steps(f, symbol)
                ^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/usr/lib/python3.11/site-packages/sympy/integrals/manualintegrate.py", line 2062, in integral_steps
    result = do_one(
             ^^^^^^^
  File "/usr/lib/python3.11/site-packages/sympy/strategies/core.py", line 108, in do_one_rl
    result = rl(expr)
             ^^^^^^^^
  File "/usr/lib/python3.11/site-packages/sympy/strategies/core.py", line 108, in do_one_rl
    result = rl(expr)
             ^^^^^^^^
  File "/usr/lib/python3.11/site-packages/sympy/strategies/core.py", line 87, in null_safe_rl
    result = rule(expr)
             ^^^^^^^^^^
  File "/usr/lib/python3.11/site-packages/sympy/integrals/manualintegrate.py", line 1801, in trig_substitution_rule
    a_positive = ((a.is_number and a > 0) or a.is_positive)
                                   ^^^^^
  File "/usr/lib/python3.11/site-packages/sympy/core/decorators.py", line 236, in _func
    return func(self, other)
           ^^^^^^^^^^^^^^^^^
  File "/usr/lib/python3.11/site-packages/sympy/core/expr.py", line 371, in __gt__
    return StrictGreaterThan(self, other)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/usr/lib/python3.11/site-packages/sympy/core/relational.py", line 822, in __new__
    raise TypeError("Invalid comparison of non-real %s" % me)
TypeError: Invalid comparison of non-real -I


```

Version info

```
>>> import sympy
>>> sympy.__version__
'1.12'

>python --version
Python 3.11.8
>
```

For reference the anti derivative should be

```
In[1]:= <<Rubi`
In[7]:= integrand=(A+B*Tan[d*x+c])/Tan[d*x+c]^(3/2)/(a+I*a*Tan[d*x+c])^2
In[8]:= Int[integrand,x]

Out[8]= (((25+21 I) A-(9-5 I) B) ArcTan[1-Sqrt[2] Sqrt[Tan[c+d x]]])/(16 Sqrt[2] a^2 d)-((1/16-I/16) ((2+23 I) A-(7+2 I) B) ArcTan[1+Sqrt[2] Sqrt[Tan[c+d x]]])/(Sqrt[2] a^2 d)-((1/32-I/32) ((23+2 I) A+(2+7 I) B) Log[1-Sqrt[2] Sqrt[Tan[c+d x]]+Tan[c+d x]])/(Sqrt[2] a^2 d)+((1/32-I/32) ((23+2 I) A+(2+7 I) B) Log[1+Sqrt[2] Sqrt[Tan[c+d x]]+Tan[c+d x]])/(Sqrt[2] a^2 d)-(5 (5 A+I B))/(8 a^2 d Sqrt[Tan[c+d x]])+(7 A+3 I B)/(8 a^2 d (1+I Tan[c+d x]) Sqrt[Tan[c+d x]])+(A+I B)/(4 d Sqrt[Tan[c+d x]] (a+I a Tan[c+d x])^2)


```


