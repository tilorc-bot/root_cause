# 21141: Expression with square and cubic roots not simplified to integer

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#21141](https://github.com/sympy/sympy/issues/21141) |
| **State** | open |
| **Labels** | `core` |
| **Opened** | 2021-03-21 |
| **Updated** | 2021-03-27 |

## Body

```python
from sympy import *
x = Symbol("x")
v = 3 - 2*x + x**3
sv = solve(v)
sv123 = sv[0]*sv[1]*sv[2]
simplify(sv123)
sv123.evalf()
```

`sv123` is supposed to be `-3`, but simplify is week to determine it. It would be also nice to have immediately `sv123` provided as `-3`.

The computed roots are:
<img src="https://render.githubusercontent.com/render/math?math=%7B%5Crm%20sv%5B0%5D%7D%3D%5Coverline%7B%5Crm%20sv%5B1%5D%7D%3D-%20%5Cfrac%7B2%7D%7B%5Cleft%28-%20%5Cfrac%7B1%7D%7B2%7D%20-%20%5Cfrac%7B%5Csqrt%7B3%7D%20i%7D%7B2%7D%5Cright%29%20%5Csqrt%5B3%5D%7B%5Cfrac%7B3%20%5Csqrt%7B633%7D%7D%7B2%7D%20%2B%20%5Cfrac%7B81%7D%7B2%7D%7D%7D%20-%20%5Cfrac%7B%5Cleft%28-%20%5Cfrac%7B1%7D%7B2%7D%20-%20%5Cfrac%7B%5Csqrt%7B3%7D%20i%7D%7B2%7D%5Cright%29%20%5Csqrt%5B3%5D%7B%5Cfrac%7B3%20%5Csqrt%7B633%7D%7D%7B2%7D%20%2B%20%5Cfrac%7B81%7D%7B2%7D%7D%7D%7B3%7D">
<img src="https://render.githubusercontent.com/render/math?math=%7B%5Crm%20sv%5B2%5D%7D%3D-%20%5Cfrac%7B%5Csqrt%5B3%5D%7B%5Cfrac%7B3%20%5Csqrt%7B633%7D%7D%7B2%7D%20%2B%20%5Cfrac%7B81%7D%7B2%7D%7D%7D%7B3%7D%20-%20%5Cfrac%7B2%7D%7B%5Csqrt%5B3%5D%7B%5Cfrac%7B3%20%5Csqrt%7B633%7D%7D%7B2%7D%20%2B%20%5Cfrac%7B81%7D%7B2%7D%7D%7D">
and `simplify(sv123)` returns
<img src="https://render.githubusercontent.com/render/math?math=-%20%5Cfrac%7B81%20%5Ccdot%202%5E%7B%5Cfrac%7B2%7D%7B3%7D%7D%20%5Csqrt%5B3%5D%7B3%20%5Csqrt%7B633%7D%20%2B%2081%7D%7D%7B128%7D%20-%20%5Cfrac%7B3%20%5Csqrt%7B633%7D%20%5Csqrt%5B3%5D%7B12%20%5Csqrt%7B633%7D%20%2B%20324%7D%7D%7B128%7D%20-%203%20%2B%20%5Cfrac%7B3%20%5Ccdot%202%5E%7B%5Cfrac%7B2%7D%7B3%7D%7D%20%5Csqrt%7B633%7D%20%5Csqrt%5B3%5D%7B3%20%5Csqrt%7B633%7D%20%2B%2081%7D%7D%7B128%7D%20%2B%20%5Cfrac%7B81%20%5Csqrt%5B3%5D%7B12%20%5Csqrt%7B633%7D%20%2B%20324%7D%7D%7B128%7D">

That expression is very easy to simplify manually until `-3`. No special tricks are required (such as brute force through defining basis of the extension field, making estimation of the result and solving so defined equation):
<img src="https://render.githubusercontent.com/render/math?math=%3D-3%2B%5Cfrac%7B3%5Csqrt%5B3%5D%7B4%7Dv%7D%7B128%7D%28-3%5E3-%5Csqrt%7B633%7D%2B%5Csqrt%7B633%7D%2B3%5E3%29%3D-3">
where 
<img src="https://render.githubusercontent.com/render/math?math=v%3D%5Csqrt%5B3%5D%7B3%5Csqrt%7B633%7D%2B81%7D">

### Problem No 2
`sv123.evalf()` returns complex number. The script should be intelligent enough and know that adding or multiplying complex conjugates in couples produces pure real number. And to fix the output, only real part of the result should be returned. The same case for square root conjugates, then the result should be rational number.

### Problem No 3
Insufficient simplification again. The result should be pure real number:
```python
sv12=sv[0]*sv[1]
simplify(sv12)
```
<img src="https://render.githubusercontent.com/render/math?math=%5Cfrac%7B%5Csqrt%5B3%5D%7B3%7D%20%5Cleft%28-%2048%20%5Csqrt%5B3%5D%7B2%7D%20-%20%5Cleft%281%20-%20%5Csqrt%7B3%7D%20i%5Cright%29%5E%7B2%7D%20%5Cleft%286%20%5Csqrt%7B633%7D%20%2B%20162%5Cright%29%5E%7B%5Cfrac%7B2%7D%7B3%7D%7D%5Cright%29%20%5Cleft%28-%2048%20%5Csqrt%5B3%5D%7B2%7D%20-%20%5Cleft%281%20%2B%20%5Csqrt%7B3%7D%20i%5Cright%29%5E%7B2%7D%20%5Cleft%286%20%5Csqrt%7B633%7D%20%2B%20162%5Cright%29%5E%7B%5Cfrac%7B2%7D%7B3%7D%7D%5Cright%29%7D%7B432%20%5Cleft%281%20-%20%5Csqrt%7B3%7D%20i%5Cright%29%20%5Cleft%281%20%2B%20%5Csqrt%7B3%7D%20i%5Cright%29%20%5Cleft%28%5Csqrt%7B633%7D%20%2B%2027%5Cright%29%5E%7B%5Cfrac%7B2%7D%7B3%7D%7D%7D%0A">

Doing the same manually:
<img src="https://render.githubusercontent.com/render/math?math=%7B%5Crm%20sv%5B0%5D%7D%3D%5Cfrac%7B2%7D%7B%28%5Cfrac%7B1%7D%7B2%7D%2B%5Cfrac%7B%5Csqrt%7B3%7D%7D%7B2%7Di%29x%7D%2B%5Cfrac%7B%28%5Cfrac%7B1%7D%7B2%7D%2B%5Cfrac%7B%5Csqrt%7B3%7D%7D%7B2%7Di%29x%7D%7B3%7D%0A%3D%28%5Cfrac%7Bx%7D%7B6%7D%2B%5Cfrac%7B1%7D%7Bx%7D%29%2B%5Cfrac%7B%5Csqrt%7B3%7D%7D%7B2%7Di%28%5Cfrac%7Bx%7D%7B3%7D-%5Cfrac%7B2%7D%7Bx%7D%29">
<img src="https://render.githubusercontent.com/render/math?math=%7B%5Crm%20sv%5B0%5Dsv%5B1%5D%7D%3D%7B%5Crm%20sv%5B0%5D%5Coverline%7Bsv%5B0%5D%7D%7D%3D%28%5Cfrac%7Bx%7D%7B6%7D%2B%5Cfrac%7B1%7D%7Bx%7D%29%5E2%2B%5Cfrac%7B3%7D%7B4%7D%28%5Cfrac%7Bx%7D%7B3%7D-%5Cfrac%7B2%7D%7Bx%7D%29%5E2%0A%3D%28%5Cfrac%7B2%7D%7Bx%7D%29%5E2%2B%28%5Cfrac%7Bx%7D%7B3%7D%29%5E2-%5Cfrac%7B2%7D%7B3%7D%3D%28%5Cfrac%7B2%7D%7Bx%7D-%5Cfrac%7Bx%7D%7B3%7D%29%5E2%2B%5Cfrac%7B2%7D%7B3%7D">
where
<img src="https://render.githubusercontent.com/render/math?math=x%3D%5Csqrt%5B3%5D%7B%5Cfrac%7B3%20%5Csqrt%7B633%7D%7D%7B2%7D%20%2B%20%5Cfrac%7B81%7D%7B2%7D%7D">

Substituting "unchangeable" repeating part, separating complex and imaginary parts and counting the product is again easy operation. It shows that the result is much more simple and **not a complex number** in contrast to the result elaborated by multiplication in sympy and using `simplify`.

