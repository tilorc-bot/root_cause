# 21744: Matplotlib deprecation: The 's' parameter of annotate() has been renamed 'text' since Matplotlib 3.3. Using `continuum_mechanics`

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#21744](https://github.com/sympy/sympy/issues/21744) |
| **State** | open |
| **Labels** | `plotting` |
| **Opened** | 2021-07-14 |
| **Updated** | 2021-12-21 |

## Body

I was following the docs examples of `sympy.physics.continuum_mechanics` and when I created a visualization of my Beam (`b`) with:

```py
p = b.draw()
p.show()
```

I got this error:

```
/opt/conda/lib/python3.7/site-packages/sympy/plotting/plot.py:1376: MatplotlibDeprecationWarning: The 's' parameter of annotate() has been renamed 'text' since Matplotlib 3.3; support for the old name will be dropped two minor releases later.
  ax.annotate(**a)
```

With a small search, I've found that it's just a little change - the name of the parameter `s` has been changed to `text`. I think it's not that hard to fix this. 

This was found in my search: <https://stackoverflow.com/questions/67369800/matplotlibdeprecationwarning-the-s-parameter-of-annotate-has-been-renamed>.
