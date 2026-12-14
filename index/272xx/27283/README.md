# 27283: Error when using Abs()

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#27283](https://github.com/sympy/sympy/issues/27283) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2024-11-19 |
| **Updated** | 2024-11-20 |

## Body

Hello everyone.
I have a problem when using the Abs() function, which in my code does not occur without it. Here is an example:

```
import sympy as sp 

x = sp.Symbol('x')
f_sym = 1 + 0.5 * sp.sin(2*x)**3
g_sym = 3 + 0.5 * sp.cos(3*x)**5
 
area_simb = sp.integrate((g_sym - f_sym), (x, 0, 2*sp.pi))
print(f"Symbolic area: {area_simb.evalf()}")
```

The above code works fine, and as a result it sends me the correct result:

`Symbolic area: 12.5663706143592`

However, when I change the line `area_simb = sp.integrate((g_sym - f_sym), (x, 0, 2*sp.pi))` to `area_simb = sp.integrate(abs(g_sym - f_sym), (x, 0, 2*sp.pi))`, an immense error shows up:

[error.txt](https://github.com/user-attachments/files/17822684/error.txt)

I would like to help fix this issue, however I am stumped due to the size of the problem. 
