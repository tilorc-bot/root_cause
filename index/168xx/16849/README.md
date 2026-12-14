# 16849: Latex pretty printing with accent and super-/subscripts 

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#16849](https://github.com/sympy/sympy/issues/16849) |
| **State** | open |
| **Labels** | `printing`, `printing.latex` |
| **Opened** | 2019-05-17 |
| **Updated** | 2019-06-09 |

## Body

Currently you can use accents in symbol names yielding latex pretty prints in jupyter notebooks such as
`sympy.Symbol('xdot')`
`>>>` ![Screen Shot 2019-05-17 at 12 17 49](https://user-images.githubusercontent.com/15340151/57921541-ddece800-789d-11e9-8854-006241fe1997.png)

You can also use super- and subscripts:
`sympy.Symbol('x^{sup}_{sub}')`
`>>>` ![Screen Shot 2019-05-17 at 12 20 40](https://user-images.githubusercontent.com/15340151/57921681-358b5380-789e-11e9-8d96-60d2e8702fad.png)

But you cannot combine them:
`sympy.Symbol('xdot^{sup}_{sub}')`
`>>>` ![Screen Shot 2019-05-17 at 12 21 21](https://user-images.githubusercontent.com/15340151/57921711-4dfb6e00-789e-11e9-812c-7a18bf273b5d.png)

