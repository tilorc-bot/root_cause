# 17546: evalf() on integral of Dirac Function

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#17546](https://github.com/sympy/sympy/issues/17546) |
| **State** | open |
| **Labels** | `Wrong Result`, `core.evalf`, `integrals` |
| **Opened** | 2019-08-29 |
| **Updated** | 2019-08-30 |

## Body

I may not be familiar with the details of `evalf()`, but I expected a non-zero answer from this integral.  

![k](https://user-images.githubusercontent.com/10778668/63974131-3d9c8700-ca7a-11e9-9471-24c32c09e19a.png)

```python
x = Symbol("x")
f = (x**3)*DiracDelta(x - 2)
g = Integral(f, (x, 0, 3))
g.evalf()
# 0
```

 Note `integrate()` works.

```python
f.integrate((x, 0, 3))
#8
```

Any ideas why I'm not getting `8` using `evalf()`? 

Update: `doit()` also returns `8`.
 


