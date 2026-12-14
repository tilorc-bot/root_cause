# 30163: integrate(1/sqrt(-z*sin(x)**2), x)

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#30163](https://github.com/sympy/sympy/issues/30163) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2026-07-29 |
| **Updated** | 2026-08-12 |

## Body

SymPy:
```python
In [3]: integrate(1/sqrt(-z*sin(x)**2), x)
Out[3]: 
⌠                   
⎮        1          
⎮ ─────────────── dx
⎮    ____________   
⎮   ╱       2       
⎮ ╲╱  -z⋅sin (x)    
⌡                   
```

WolframAlpha:
<img width="1040" height="193" alt="Image" src="https://github.com/user-attachments/assets/5488aa0c-aefb-4260-ac1d-36e02114e71b" />

Steps:

$$
\int \frac{dx}{\sqrt{-z\sin^2(x)}}
$$

Differentiate the algebraic factor

$$
\frac{d}{dx}\left(\frac{\sin(x)}{\sqrt{-z\sin^2(x)}}\right)=\frac{\cos(x)}{\sqrt{-z\sin^2(x)}}
-\frac{\sin(x)\left(-z\sin(x)\cos(x)\right)}
{\left(-z\sin^2(x)\right)^{3/2}}=0.
$$

Hence,

$$
\frac{\sin(x)}{\sqrt{-z\sin^2(x)}}
$$

is constant (away from branch points), so it may be treated as a constant factor during integration.

Rewrite the integrand as

$$
\frac{1}{\sqrt{-z\sin^2(x)}}=\frac{\sin(x)}{\sqrt{-z\sin^2(x)}}\csc(x).
$$

Using

$$
\int \csc(x)\,dx=-\text{atanh}(\cos(x)),
$$

gives

$$
\int \frac{dx}{\sqrt{-z\sin^2(x)}}=-\frac{\sin(x)\text{atanh}(\cos(x))}
{\sqrt{-z\sin^2(x)}} + C.
$$

