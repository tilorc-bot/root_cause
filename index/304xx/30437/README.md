# 30437: integrate(1/(x*sqrt(exp(x))))

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#30437](https://github.com/sympy/sympy/issues/30437) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2026-09-07 |
| **Updated** | 2026-09-12 |

## Body

SymPy:

```python
In [2]: integrate(1/(x*sqrt(exp(x))))
Out[2]:
⌠
⎮     1
⎮ ───────── dx
⎮      ____
⎮     ╱  x
⎮ x⋅╲╱  ℯ
⌡
```

WolframAlpha:

<img width="1040" height="177" alt="Image" src="https://github.com/user-attachments/assets/9321dea9-348f-4216-a78d-68098949d8b3" />

Steps:

$$
\int \frac{1}{x\sqrt{e^x}}\,dx
$$

$$
= \int \frac{1}{xe^{x/2}}\,dx
$$

$$
= \int \frac{e^{-x/2}}{x}\,dx
$$

$$
u=-\frac{x}{2},\qquad du=-\frac12dx,\qquad x=-2u
$$

$$
\int \frac{e^{-x/2}}{x}\,dx=\int \frac{e^u}{-2u}(-2\,du)
$$

$$
=\int\frac{e^u}{u}\,du
$$

$$
=\text{Ei}(u)+C
$$

$$
=\boxed{\text{Ei}\left(-\frac{x}{2}\right)+C}
$$

$$
e^{-x/2}\sqrt{e^x}=1
$$

$$
\boxed{
e^{-x/2}\sqrt{e^x}\text{Ei}\left(-\frac{x}{2}\right)+C
}
$$

