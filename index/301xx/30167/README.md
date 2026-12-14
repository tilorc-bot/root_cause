# 30167: integrate(x/(exp(x)-1), x)

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#30167](https://github.com/sympy/sympy/issues/30167) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2026-07-29 |
| **Updated** | 2026-09-20 |

## Body

SymPy:

```python
In [8]: integrate(x/(exp(x)-1), x)
Out[8]: 
⌠          
⎮   x      
⎮ ────── dx
⎮  x       
⎮ ℯ  - 1   
⌡          

```

WolframAlpha:

<img width="789" height="206" alt="Image" src="https://github.com/user-attachments/assets/784e287d-7ef9-4b50-921d-b86ef4204772" />

To solve this, we need the dilog rule and partial fraction decomposition (already implemented in #29654), and to do a u-substitution such that `u=exp(x)-1` -> `x=ln(u+1)`. Currently, the re-substitution of x as `ln(u+1)` is not possible because `substitution_rule` only tries substituting literal identical terms, so it fails. #30001 does not cover this case.
