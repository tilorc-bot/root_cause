# 16797: Powers of rectangular and exponential form of complex numbers are not equivalent for simplify

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#16797](https://github.com/sympy/sympy/issues/16797) |
| **State** | open |
| **Labels** | `simplify` |
| **Opened** | 2019-05-09 |
| **Updated** | 2019-05-10 |

## Body

Hi! This code

```python
import sympy as sym
sym.init_printing()
n = sym.symbols('n', integer=True)
a = sym.I**n
b = sym.E**(sym.I * sym.pi / 2 * n)
sym.simplify(a - b)
```
outputs

<img src="https://render.githubusercontent.com/render/math?math=\displaystyle i^{n} - e^{\frac{i \pi n}{2}}">.

However, I would expect it to do the simplification and return <img src="https://render.githubusercontent.com/render/math?math=0"> instead.

Note that when <img src="https://render.githubusercontent.com/render/math?math=n"> is a constant instead of a symbol, it works:

```python
import sympy as sym
sym.init_printing()
n = 2
a = sym.I**n
b = sym.E**(sym.I * sym.pi / 2 * n)
sym.simplify(a - b)
```
outputs

<img src="https://render.githubusercontent.com/render/math?math=0">.
