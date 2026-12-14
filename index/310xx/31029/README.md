# 31029: `integrate(1/(x*sqrt(1 - log(x)**2)), (x, 1, E))`

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#31029](https://github.com/sympy/sympy/issues/31029) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2026-11-10 |
| **Updated** | 2026-11-13 |

## Body

sympy commit hash: 6f70679a48996f0bfe872b504e2d1345e3e3e73b (current master)

---

```python
In [1]: x = symbols('x')

In [2]: print(integrate(1/(x*sqrt(1 - log(x)**2)), (x, 1, E)))
Integral(1/(x*sqrt(-(log(x) - 1)*(log(x) + 1))), (x, 1, E))
```

---

Expected result = `pi/2`

---

```math
\begin{aligned}
&\text{Let }u=\ln x,\quad \frac{du}{dx}=\frac{1}{x} \\
&\int_{1}^{e}\frac{dx}{x\sqrt{1-(\ln x)^2}}=\int_{0}^{1}\frac{du}{\sqrt{1-u^2}}=\frac{\pi}{2}
\end{aligned}
```


