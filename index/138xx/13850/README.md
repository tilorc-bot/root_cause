# 13850: Integration result appears to use a different branch of polylog

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#13850](https://github.com/sympy/sympy/issues/13850) |
| **State** | open |
| **Labels** | `integrals`, `integrals.meijerg` |
| **Opened** | 2018-01-06 |
| **Updated** | 2026-09-05 |

## Body

The following is close to being correct:
```
>>> x = symbols('x', positive=True)
>>> integrate(log(x)/(1+x), (x, 0, 1))
pi**2/6 - polylog(2, 2) + I*pi*log(2)    # -0.822467033424113 + 4.3551721806072*I
``` 
The real part is fine. The imaginary part is (obviously) wrong. Indeed, polylog(2, 2) is `pi**2/4 - I*pi*log(2)` and so we end up with extra `2*I*pi*log(2)`. 

My first guess was that polylog terms comes from somewhere where it's understood to have a different branch cut, equating to  `pi**2/4 + I*pi*log(2)`  at 2. 

Or perhaps it's the branching of log that's treated wrong here. The indefinite integral is returned as 
```  
>>> integrate(log(x)/(1+x), x)
I*pi*log(x + 1) - polylog(2, x + 1)
```
This is incorrect; the derivative of that function is `(log(-x) + i*pi) / (x+1)`, which isn't equivalent to `log(x)/(x+1)`, even for positive x. 

Why SymPy makes this mistake seems related to #13853. From its point of view, the derivative is `-polylog(1, x + 1)/(x + 1) + I*pi/(x + 1)`  (correct) which it turns (with current form of expand_func) into 
```
log((x + 1)*exp_polar(-I*pi) + 1)/(x + 1) + I*pi/(x + 1)
``` 
Using that log(exp_polar(-I*pi)) =  - I *pi, we get `log(x + exp_polar(I*pi) + 1)/(x + 1)` which is `log(x)/(x+1)`. So the antiderivative seems correct, even though it isn't.  Faulty `expand_func` makes a wrong antiderivative appear to be correct.
