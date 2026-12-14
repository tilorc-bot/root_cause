# 22070: simplification of cos(arccot(x) is wrong

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#22070](https://github.com/sympy/sympy/issues/22070) |
| **State** | open |
| **Labels** | `functions` |
| **Opened** | 2021-09-10 |
| **Updated** | 2023-12-11 |

## Body

The simplification of `cos(arccot(x)` is according to [wikipedia](https://en.wikipedia.org/wiki/Inverse_trigonometric_functions#Relationships_between_trigonometric_functions_and_inverse_trigonometric_functions) 

```latex
cos(arccot(x) = x / sqrt{x^2 + 1}
```

But Sympy gives
```latex
cos(arccot(x) = 1 / sqrt{1/x^2 + 1}
```
which has a singularity, and problems with the sign for `x < 0`. The difference is shown in the plot below

![image](https://user-images.githubusercontent.com/12700929/132905225-9bed0dc4-b86b-48f2-b863-0f61237c6c7a.png)

Code to reproduce:
```python
import numpy
import sympy
import matplotlib.pyplot as plt

sym = sympy.cos(sympy.acot(s))
wiki = s / sympy.sqrt(s**2 + 1)

sym_fct = sympy.lambdify(s, sym)
wiki_fct = sympy.lambdify(s, wiki)

s_values = numpy.linspace(-4, 4, 100)

fig = plt.figure()
axis = fig.add_subplot(1, 1, 1)
axis.plot(s_values, wiki_fct(s_values), label='Wikipedia')
axis.plot(s_values, sym_fct(s_values), label='Sympy')
axis.legend()

plt.show()
```
