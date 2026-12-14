# 30136: integrate ln(1+exp(2*x))

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#30136](https://github.com/sympy/sympy/issues/30136) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2026-07-25 |
| **Updated** | 2026-07-25 |

## Body

SymPy:

```python
In [1]: integrate(ln(1+exp(2*x)))
Out[1]:
                    ⌠
                    ⎮     2⋅x
     ⎛ 2⋅x    ⎞     ⎮  x⋅ℯ
x⋅log⎝ℯ    + 1⎠ - 2⋅⎮ ──────── dx
                    ⎮  2⋅x
                    ⎮ ℯ    + 1
                    ⌡
```

WolframAlpha:

<img width="1040" height="206" alt="Image" src="https://github.com/user-attachments/assets/9a31dfc1-aab3-49a8-86ac-d409931c1dac" />

In order to solve this integral we need to take u=exp(2*x) -> du=2*exp(2*x)*dx -> du=2*u*du. Inspecting `find_substitution`, we find that it does in fact reach this form. However, because there exists no dilog rule. The integrator skips this form and later tries IBP and returns it. In this case, the substituted form is actually solvable by the meijerg integrator, so the only issue is the inability to use it after the u-sub step.
