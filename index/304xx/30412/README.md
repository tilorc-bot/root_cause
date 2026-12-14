# 30412: integrate x*W(x)

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#30412](https://github.com/sympy/sympy/issues/30412) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2026-09-04 |
| **Updated** | 2026-09-04 |

## Body

```python
In [13]: integrate(x*LambertW(x), x)
Out[13]:
⌠
⎮ x⋅W(x) dx
⌡

```

WolframAlpha:

<img width="1040" height="178" alt="Image" src="https://github.com/user-attachments/assets/98128f85-d398-4c15-9342-3b6d2dd93c57" />

Steps:

$$
\int xW(x)\,dx
$$

$$
W(x)e^{W(x)}=x
$$

$$
w=W(x),\qquad x=we^w
$$

$$
dx=e^w(1+w)\,dw
$$

$$
\int xW(x)\,dx=\int (we^w)w\,e^w(1+w)\,dw
$$

$$
=\int (w^3+w^2)e^{2w}\,dw
$$

$$
=e^{2w}\left(\frac{w^3}{2}+\frac{w^2}{4}-\frac{w}{4}+\frac18\right)+C
$$

$$
=\frac{e^{2w}}{8}\left(4w^3+2w^2-2w+1\right)+C
$$

$$
e^w=\frac{x}{w}\quad\Longrightarrow\quad e^{2w}=\frac{x^2}{w^2}
$$

$$
=\frac{x^2}{8w^2}\left(4w^3+2w^2-2w+1\right)+C
$$

$$
\boxed{\int xW(x)\,dx=\frac{x^2\left(4W(x)^3+2W(x)^2-2W(x)+1\right)}{8W(x)^2}+C}
$$

