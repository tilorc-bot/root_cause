# 11744: Category theory module Xy-pic diagram label placement could be better

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#11744](https://github.com/sympy/sympy/issues/11744) |
| **State** | open |
| **Labels** | `categories` |
| **Opened** | 2016-10-17 |
| **Updated** | 2016-10-17 |

## Body

Here is an example, from the SymPy paper: ![screen shot 2016-10-17 at 5 23 12 pm](https://cloud.githubusercontent.com/assets/71486/19456229/72d4464e-948e-11e6-8eb1-5f90c05ec33e.png)

The Xy-pic code for this is 

```
  \centerline{
    \xymatrix{
      A \ar[r]_{f} \ar@/^3mm/[rr]^{h_{2}} \ar@(u,l)[]^{l_{A}} \ar@/^3mm/@(l,d)[]^{n_{A}} & B \ar[d]^{g} & D \ar[l]^{k} \ar@/_7mm/[ll]_{h} \ar@/_11mm/[ll]_{h_{1}} \ar@(r,u)[]^{l_{D}} \ar@/^3mm/@(d,r)[]^{n_{D}} \\
      & C \ar@(l,d)[]^{l_{C}} \ar@/^3mm/@(d,r)[]^{n_{C}} &
    }
  }
```

I do not know the SymPy code to generate it (CC @scolobb). 

As you can see, the labels for some of the arrows are covered up. The would be better placed on the outside. 

