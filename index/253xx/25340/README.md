# 25340: Use of Minimal Realization

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#25340](https://github.com/sympy/sympy/issues/25340) |
| **State** | open |
| **Labels** | `GSoC`, `physics.control` |
| **Opened** | 2023-07-08 |
| **Updated** | 2025-10-07 |

## Body

Although SymPy has `simplify` method which the user can apply manually. But in some instances, it is expected that the result is in a minimal format. MATLAB internally uses a `minreal()` function for this.

**MATLAB** 
```
K = 2;
G = tf([1 2],[1 .5 3])
H = feedback(G,K)
H

      s + 2
  ---------------
  s^2 + 2.5 s + 7
```


**SymPy**
```
>>> tf1 = TransferFunction(2, 1, s)
>>> tf2 = TransferFunction(s + 2, s**2 + S(1/2)*s + 3, s)
>>> pprint(Feedback(tf2, tf1).doit())

                 2            
     (s + 2) ⋅ ⎝s  + 0.5⋅s + 3⎠
─────────────────────────────
   2                  2            
⎝s  + 0.5⋅s + 3⎠ ⋅ ⎝s  + 2.5⋅s + 7⎠
```

Here actually poles of numerator have been added both in the numerator and in the denominator which is not a good practice as explained by this [link](https://in.mathworks.com/help/control/ug/using-feedback-to-close-feedback-loops.html). 
It gives inaccurate results for frequency response as the order of the transfer function inputs increase.
