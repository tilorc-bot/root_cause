# 25941: non-deterministic behavior (wrong result vs unhandled exception) of solveset for a trig equation

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#25941](https://github.com/sympy/sympy/issues/25941) |
| **State** | open |
| **Labels** | `core.evalf` |
| **Opened** | 2023-11-29 |
| **Updated** | 2023-12-21 |

## Body

There's some weird behaviour with `solveset(sin(x)*cos(x/2)-1)`. (The equation is mentioned in #17358).

Sympy 1.6 returns the empty set (wrong result), whereas later versions, including current master, raise an exception most of the time.

At least for current master I'm seeing **non-deterministic behavior**: In most calls there are uncaught exceptions, but sometimes Sympy spews out a huge mess that is supposed to be the solution set of the equation. In order to reproduce this weird behaviour, it's sufficient to just recall the previous input in the same session (e.g. up arrow when using isympy) and rerun until the response changes.

The "solution" it proposes can be trimmed down using `simplify` and `N()` to the following:
```
{12.5663706143592⋅n + 5.07231086978564 - 0.609377863436006⋅ⅈ │ n ∊ ℤ} ∪ {12.5663706143592⋅n + 1.21087443739395 + 0.609377863436006⋅ⅈ │ n ∊ ℤ} ∪ {12.5663706143592⋅n - 3.1415926535897 ↪

↪ 9 + 1.21875572687201⋅ⅈ │ n ∊ ℤ} ∪ {12.5663706143592⋅n + 1.21087443739395 - 0.609377863436006⋅ⅈ │ n ∊ ℤ} ∪ {12.5663706143592⋅n + 5.07231086978564 + 0.609377863436006⋅ⅈ │ n ∊ ℤ} ∪ { ↪

↪ 12.5663706143592⋅n + <-6.28318530717959 - 1.0⋅π, -6.28318530717959 + 1.0⋅π> - 1.21875572687201⋅ⅈ │ n ∊ ℤ}
```
Note the `AccumBounds` in the output...

The stacktrace in case of the exception is quite long. It seems to be **related to the assumptions system and to evalf.** Snippets:
```
In [14]: solveset(sin(x)*cos(x/2)-1)                                                       
---------------------------------------------------------------------------
KeyError                                  Traceback (most recent call last)
File ~/sympy3/sympy/core/assumptions.py:499, in make_property.<locals>.getit(self=-4*(4*re(1/((-1/2 + sqrt(3)*I/2)*(-19*I + 3*sqrt...(1/3)))/3 - (19 - 3*sqrt(33))**(1/3)/3 - 1/3))**6)
    498 try:
--> 499     return self._assumptions[fact]
        self._assumptions = {}
        fact = 'infinite'
        self = -4*(4*re(1/((-1/2 + sqrt(3)*I/2)*(-19*I + 3*sqrt(33)*I)**(1/3)))/3 + I*(4*im(1/((-1/2 + sqrt(3)*I/2)*(-19*I + 3*sqrt(33)*I)**(1/3)))/3 - (19 - 3*sqrt(33))**(1/3)/3 - 1/
3))**3 - I*(4*re(1/((-1/2 + sqrt(3)*I/2)*(-19*I + 3*sqrt(33)*I)**(1/3)))/3 + I*(4*im(1/((-1/2 + sqrt(3)*I/2)*(-19*I + 3*sqrt(33)*I)**(1/3)))/3 - (19 - 3*sqrt(33))**(1/3)/3 - 1/3))**4 
+ I*(4*re(1/((-1/2 + sqrt(3)*I/2)*(-19*I + 3*sqrt(33)*I)**(1/3)))/3 + I*(4*im(1/((-1/2 + sqrt(3)*I/2)*(-19*I + 3*sqrt(33)*I)**(1/3)))/3 - (19 - 3*sqrt(33))**(1/3)/3 - 1/3))**2 - I*(4*
re(1/((-1/2 + sqrt(3)*I/2)*(-19*I + 3*sqrt(33)*I)**(1/3)))/3 + I*(4*im(1/((-1/2 + sqrt(3)*I/2)*(-19*I + 3*sqrt(33)*I)**(1/3)))/3 - (19 - 3*sqrt(33))**(1/3)/3 - 1/3))**6
    500 except KeyError:

KeyError: 'infinite'                                                                       

During handling of the above exception, another exception occurred:        
                                                                                                                                                                                       
KeyError                                  Traceback (most recent call last)
File ~/sympy3/sympy/core/assumptions.py:499, in make_property.<locals>.getit(self=I*(4*re(1/((-1/2 + sqrt(3)*I/2)*(-19*I + 3*sqrt(...(1/3)))/3 - (19 - 3*sqrt(33))**(1/3)/3 - 1/3))**2)
    498 try:                                                                                                                                                                           
--> 499     return self._assumptions[fact]
        self._assumptions = {}                                                                                                                                                         
        fact = 'infinite'
        self = I*(4*re(1/((-1/2 + sqrt(3)*I/2)*(-19*I + 3*sqrt(33)*I)**(1/3)))/3 + I*(4*im(1/((-1/2 + sqrt(3)*I/2)*(-19*I + 3*sqrt(33)*I)**(1/3)))/3 - (19 - 3*sqrt(33))**(1/3)/3 - 1/3
))**2               
    500 except KeyError:
                                                                                           
KeyError: 'infinite'
                                                                                           
During handling of the above exception, another exception occurred:
(...)
```
and
```
uring handling of the above exception, another exception occurred:

ZeroDivisionError                         Traceback (most recent call last)
Cell In[14], line 1
----> 1 solveset(sin(x)*cos(x/2)-1)
        sin = sin
        x = x
        cos = cos

File ~/sympy3/sympy/solvers/solveset.py:2262, in solveset(f=sin(x)*cos(x/2) - 1, symbol=x, domain=Complexes)
   2260 if symbol not in _rc:
   2261     x = _rc[0] if domain.is_subset(S.Reals) else _rc[1]
-> 2262     rv = solveset(f.xreplace({symbol: x}), x, domain)
        f = sin(x)*cos(x/2) - 1
        symbol = x
        domain = Complexes
        x = _C
   2263     # try to use the original symbol if possible
   2264     try:

File ~/sympy3/sympy/solvers/solveset.py:2286, in solveset(f=sin(_C)*cos(_C/2) - 1, symbol=_C, domain=Complexes)
   2283     f = f.xreplace({d: e})
   2284 f = piecewise_fold(f)
-> 2286 return _solveset(f, symbol, domain, _check=True)
        f = sin(_C)*cos(_C/2) - 1
        symbol = _C
        domain = Complexes

File ~/sympy3/sympy/solvers/solveset.py:1063, in _solveset(f=sin(_C)*cos(_C/2) - 1, symbol=_C, domain=Complexes, _check=True)
   1060     result = Union(*[solver(m, symbol) for m in f.args])
   1061 elif not invert_trig and (_is_function_class_equation(TrigonometricFunction, f, symbol) or \
   1062         _is_function_class_equation(HyperbolicFunction, f, symbol)):
-> 1063     result = _solve_trig(f, symbol, domain)
        f = sin(_C)*cos(_C/2) - 1
        result = EmptySet
        domain = Complexes
        symbol = _C
   1064 elif isinstance(f, arg):
   1065     a = f.args[0]

(...)
File ~/sympy3/sympy/core/assumptions.py:559, in _ask(fact='rational', obj=-2*pi + 2*atan((8*im(1/((I*(-19 + 3*sqrt(33)))**...I*(-19 + 3*sqrt(33)))**(1/3)*(-1 + sqrt(3)*I))))))        
    557 handler_i = handler_map.get(fact_i)                                                                                                                                            
    558 if handler_i is not None:                                                                                                                                                      
--> 559     fact_i_value = handler_i(obj)                                                                                                                                              
        obj = -2*pi + 2*atan((8*im(1/((I*(-19 + 3*sqrt(33)))**(1/3)*(-1 + sqrt(3)*I))) - (19 - 3*sqrt(33))**(1/3) - 1)/(8*re(1/((I*(-19 + 3*sqrt(33)))**(1/3)*(-1 + sqrt(3)*I)))))     
        fact_i_value = None                                                                                                                                                            
        handler_i = <function Add._eval_is_extended_negative at 0x7f59a3031360>                                                                                                        
    561 # If we get a new value for fact_i then we should update our knowledge                                                                                                         
    562 # of fact_i as well as any related facts that can be inferred using the                                                                                                        
    563 # inference rules connecting the fact_i and any other fact values that                                                                                                         
    564 # are already known.                                                                                                                                                           
    565 if fact_i_value is not None:                                                                                                                                                   
                                            
(...)

File ~/sympy3/sympy/core/evalf.py:1483, in evalf(x=1/re(1/((I*(-19 + 3*sqrt(33)))**(1/3)*(-1 + sqrt(3)*I))), prec=15, options={'maxprec': 333})
   1481 try:
   1482     rf = evalf_table[type(x)]
-> 1483     r = rf(x, prec, options)
        rf = <function evalf_pow at 0x7f59a30dd2d0>
        x = 1/re(1/((I*(-19 + 3*sqrt(33)))**(1/3)*(-1 + sqrt(3)*I)))
        prec = 15
        options = {'maxprec': 333}
   1484 except KeyError:
   1485     # Fall back to ordinary evalf if possible
   1486     if 'subs' in options:

File ~/sympy3/sympy/core/evalf.py:785, in evalf_pow(v=1/re(1/((I*(-19 + 3*sqrt(33)))**(1/3)*(-1 + sqrt(3)*I))), prec=15, options={'maxprec': 333})
    783 # Real to integer power
    784 if re and not im:
--> 785     return mpf_pow_int(re, p, target_prec), None, target_prec, None
        target_prec = 15
        p = -1
        re = (0, 0, 0, 0)
    786 # (x*I)**n = I**n * x**n
    787 if im and not re:

File ~/miniconda3/envs/sympy310/lib/python3.10/site-packages/mpmath/libmp/libmpf.py:1070, in mpf_pow_int(s=(0, 0, 0, 0), n=-1, prec=15, rnd='d')
   1068     bc += bctable[int(man>>bc)]
   1069     return normalize1(0, man, exp+exp, bc, prec, rnd)
-> 1070 if n == -1: return mpf_div(fone, s, prec, rnd)
        s = (0, 0, 0, 0)
        n = -1
        n == -1 = True
        fone = (0, 1, 0, 1)
        prec = 15
        rnd = 'd'
   1071 if n < 0:
   1072     inverse = mpf_pow_int(s, -n, prec+5, reciprocal_rnd[rnd])

File ~/miniconda3/envs/sympy310/lib/python3.10/site-packages/mpmath/libmp/libmpf.py:960, in mpf_div(s=(0, 1, 0, 1), t=(0, 0, 0, 0), prec=15, rnd='d')
    958     return fzero
    959 if t == fzero:
--> 960     raise ZeroDivisionError
    961 s_special = (not sman) and sexp
    962 t_special = (not tman) and texp

ZeroDivisionError:
```

The division by zero exception can be reproduced by calling the internal `evalf` function as such:
```
In [1]: from sympy.core.evalf import evalf

In [2]: x=1/re(1/((I*(-19 + 3*sqrt(33)))**(1/3)*(-1 + sqrt(3)*I)))

In [3]: evalf(x, prec=15, options={'maxprec':333})
---------------------------------------------------------------------------
ZeroDivisionError                         Traceback (most recent call last)
Cell In[3], line 1
----> 1 evalf(x, prec=15, options={'maxprec':333})

File ~/sympy3/sympy/core/evalf.py:1483, in evalf(x, prec, options)
   1481 try:
   1482     rf = evalf_table[type(x)]
-> 1483     r = rf(x, prec, options)
   1484 except KeyError:
   1485     # Fall back to ordinary evalf if possible
   1486     if 'subs' in options:

File ~/sympy3/sympy/core/evalf.py:785, in evalf_pow(v, prec, options)
    783 # Real to integer power
    784 if re and not im:
--> 785     return mpf_pow_int(re, p, target_prec), None, target_prec, None
    786 # (x*I)**n = I**n * x**n
    787 if im and not re:

File ~/miniconda3/envs/sympy310/lib/python3.10/site-packages/mpmath/libmp/libmpf.py:1070, in mpf_pow_int(s, n, prec, rnd)
   1068     bc += bctable[int(man>>bc)]
   1069     return normalize1(0, man, exp+exp, bc, prec, rnd)
-> 1070 if n == -1: return mpf_div(fone, s, prec, rnd)
   1071 if n < 0:
   1072     inverse = mpf_pow_int(s, -n, prec+5, reciprocal_rnd[rnd])

File ~/miniconda3/envs/sympy310/lib/python3.10/site-packages/mpmath/libmp/libmpf.py:960, in mpf_div(s, t, prec, rnd)
    958     return fzero
    959 if t == fzero:
--> 960     raise ZeroDivisionError
    961 s_special = (not sman) and sexp
    962 t_special = (not tman) and texp

ZeroDivisionError:
```

The division by zero exception can be reproduced by this input:
```
In [1]: %xmode Verbose
Exception reporting mode: Verbose
                                             
In [2]: from sympy.core.evalf import evalf                                                 

In [3]: x=1/re(1/((I*(-19 + 3*sqrt(33)))**(1/3)*(-1 + sqrt(3)*I)))                                                                                                                     
                                             
In [4]: evalf(x, prec=15, options={'maxprec':333})
---------------------------------------------------------------------------
ZeroDivisionError                         Traceback (most recent call last)
Cell In[4], line 1                     
----> 1 evalf(x, prec=15, options={'maxprec':333})
        x = 1/re(1/((I*(-19 + 3*sqrt(33)))**0.333333333333333*(-1 + sqrt(3)*I)))

File ~/sympy3/sympy/core/evalf.py:1483, in evalf(x=1/re(1/((I*(-19 + 3*sqrt(33)))**0.333333333333333*(-1 + sqrt(3)*I))), prec=15, options={'maxprec': 333})
   1481 try:
   1482     rf = evalf_table[type(x)]
-> 1483     r = rf(x, prec, options)
        rf = <function evalf_pow at 0x7fb45da41ea0>
        x = 1/re(1/((I*(-19 + 3*sqrt(33)))**0.333333333333333*(-1 + sqrt(3)*I)))
        prec = 15
        options = {'maxprec': 333}
   1484 except KeyError:
   1485     # Fall back to ordinary evalf if possible
   1486     if 'subs' in options:

File ~/sympy3/sympy/core/evalf.py:785, in evalf_pow(v=1/re(1/((I*(-19 + 3*sqrt(33)))**0.333333333333333*(-1 + sqrt(3)*I))), prec=15, options={'maxprec': 333})
    783 # Real to integer power
    784 if re and not im:
--> 785     return mpf_pow_int(re, p, target_prec), None, target_prec, None
        target_prec = 15
        p = -1
        re = (0, 0, 0, 0)
    786 # (x*I)**n = I**n * x**n
    787 if im and not re:


File ~/miniconda3/envs/sympy310/lib/python3.10/site-packages/mpmath/libmp/libmpf.py:1070, in mpf_pow_int(s=(0, 0, 0, 0), n=-1, prec=15, rnd='d')
   1068     bc += bctable[int(man>>bc)]
   1069     return normalize1(0, man, exp+exp, bc, prec, rnd)
-> 1070 if n == -1: return mpf_div(fone, s, prec, rnd)
        s = (0, 0, 0, 0)
        n = -1
        n == -1 = True
        fone = (0, 1, 0, 1)
        prec = 15
        rnd = 'd'
   1071 if n < 0:
   1072     inverse = mpf_pow_int(s, -n, prec+5, reciprocal_rnd[rnd])

File ~/miniconda3/envs/sympy310/lib/python3.10/site-packages/mpmath/libmp/libmpf.py:960, in mpf_div(s=(0, 1, 0, 1), t=(0, 0, 0, 0), prec=15, rnd='d')
    958     return fzero
    959 if t == fzero:
--> 960     raise ZeroDivisionError
    961 s_special = (not sman) and sexp
    962 t_special = (not tman) and texp

ZeroDivisionError:
```
I'm not quite sure what to make of it as I'm not familiar with the assumptions/evalf/mpmath internals.
