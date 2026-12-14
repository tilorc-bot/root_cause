# 30029: Wrong differentiation of power function

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#30029](https://github.com/sympy/sympy/issues/30029) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2026-07-07 |
| **Updated** | 2026-07-07 |

## Body

Differentiation of the power function should include a bit of reasoning about its exponent. Otherwise it leads to obviously wrong results in more complex expressions.

```python
import sympy as sm

n = sm.symbols("n", integer=True, positive=True)
i = sm.Idx("i", n+1)
t = sm.Symbol("t", real=True)

sm.pprint(sm.diff(t**i, t))

b = sm.IndexedBase("b", n + 1, real=True)
x = sm.Sum(b[i] * t**i, (i, 0, n))
sm.pprint(x)

dx = sm.diff(x, t)
sm.pprint(dx)
```

Result:
```
 i  
t ⋅i
────
 t  
  n          
 ___         
 ╲           
  ╲    i     
  ╱   t ⋅b[i]
 ╱           
 ‾‾‾         
i = 0        
 n             
____           
╲              
 ╲     i       
  ╲   t ⋅i⋅b[i]
  ╱   ─────────
 ╱        t    
╱              
‾‾‾‾           
i = 0          
```

**Upd:** Added range to the index `i`—result is the same.
**Upd 2:** Changing to `i = sm.symbols("i", integer=True, nonnegative=True)` also does not change the outcome.
