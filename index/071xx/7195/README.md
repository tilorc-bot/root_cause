# 7195: Poly.coeff works only after .simply().expand()

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#7195](https://github.com/sympy/sympy/issues/7195) |
| **State** | open |
| **Labels** | `imported`, `polys` |
| **Opened** | 2013-11-07 |
| **Updated** | 2019-04-26 |

## Body

Hello,

I am using sympy 0.7.3 with a rather huge polynomial. 

Where p is a polynomial in terms of multiple variables, one of which is y1, I run:
p.coeff(y1)
which outputs "0".
But, if I run:
p.simply().expand().coeff(y1)
I get the proper coefficient.
Is this expected? It seems like incorrect behavior. I would expect the same result in both cases. For the size of expression I'm dealing with, running .simplify().expand() takes a minute or two, so this workaround is suboptimal. 

Thanks,
Ben

