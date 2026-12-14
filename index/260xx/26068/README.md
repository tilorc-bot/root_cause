# 26068: Wrong simplification when using Abs()

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#26068](https://github.com/sympy/sympy/issues/26068) |
| **State** | open |
| **Labels** | `integrals` |
| **Opened** | 2024-01-12 |
| **Updated** | 2024-02-21 |

## Body

When trying to solve the following Integral $$L = \int_{0}^{2\pi} \sqrt{\vert\cos{(2 \tau)}\vert} \mathrm{ d} \tau$$ i get a wrong Solution with $L \in \mathbb{C} \land \Im{(L)} \neq 0$ wich is definitely wrong! If i add the following simplification the output is correct $$L = \int_{0}^{2\pi} \sqrt{\vert\cos{(2 \tau)}\vert} \mathrm{d} \tau = 8 \int_{0}^{\frac{\pi}{4}} \sqrt{\cos{(2 \tau)}} \mathrm{d} \tau.$$


```python
limits = [0, 2 * smp.pi]
tau = smp.S("tau")
s = smp.Matrix([
    [smp.cos(tau)], 
    [smp.sin(tau)]
])

dp.display(dp.Math(f"\\boldsymbol{{\\sf{{s}}}}(\\tau) = {smp.latex(s)}"))
dp.display(dp.Math(f"\\boldsymbol{{\\sf{{\\dot s}}}}(\\tau) = {smp.latex(d_s := s.diff(tau))}"))
dp.display(dp.Math(f"||\\boldsymbol{{\\sf{{\\dot s}}}}(\\tau)|| = {smp.latex(v := smp.simplify(smp.sqrt(smp.Abs(d_s[0]**2 - d_s[1]**2))))}"))
dp.display(dp.Math(f"L = {smp.latex(I := smp.integrate(v, (tau, 0, 2*smp.pi)))} \\approx {smp.latex(I.evalf(3))}"))
dp.display(dp.Math(f"L = {smp.latex(I := 8*smp.integrate(v, (tau, 0, smp.pi/4)))} \\approx {smp.latex(I.evalf(3))}"))
```
Output:
![CleanShot 2024-01-12 at 21 40 02](https://github.com/sympy/sympy/assets/37959269/24bc8fac-81d1-4d67-bcfd-56390ae7cf01)

The first three terms are correct but the last term on the third line is incrorrect $$L=\int_0^{\frac{\pi}{4}} \sqrt{\cos (2 \tau)} \mathrm{d} \tau+\int_{\frac{3 \pi}{4}}^\pi \sqrt{\cos (2 \tau)} \mathrm{d} \tau+\int_{\frac{\pi}{4}}^{\frac{3 \pi}{4}} \sqrt{-\cos (2 \tau)} \mathrm{d} \tau+\int_\pi^{2 \pi} \sqrt{-\cos (2 \tau)} \mathrm{d} \tau$$ and the result of it is in $\mathbb{C} \land \Im{(L)} \neq 0$.
