# 28229: Tensor Module contracted index not displaying properly

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#28229](https://github.com/sympy/sympy/issues/28229) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2025-07-10 |
| **Updated** | 2025-07-11 |

## Body

The following expression
`
Christoffel = g(sigma,rho) * PartialDerivative(g(-sigma,-mu), x(nu))
`
is being displayed as

`\displaystyle g{}^{\rhoL_{0}}\frac{\partial}{\partial {x{}^{\nu}}}{g{}_{L_{0}\mu}}`

Here L{0} is the contracted index. In jupyter notebook or latex, g^{\rhoL_0} will not render, because it will interpret \rhoL_0 as a single latex command, rather than the two indices \rho and L_0.

Believe this would not be too difficult of a fix, just have to add a space between the indices in display, or put {} around each index that appears in the tensor.


