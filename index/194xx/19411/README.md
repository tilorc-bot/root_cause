# 19411: Use canonical symbols for physics constants

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#19411](https://github.com/sympy/sympy/issues/19411) |
| **State** | open |
| **Labels** | `physics.units` |
| **Opened** | 2020-05-23 |
| **Updated** | 2020-05-23 |

## Body

`boltzmann` currently renders as 
![image](https://user-images.githubusercontent.com/4688870/82729045-f2b25600-9d11-11ea-8b85-cd0ceb11ceb9.png)

It'd be much better if it rendered as `$k_{b}$`

Since there may be a disagreement between what's the "canonical" symbol, I think it'd be good to find what practitioners in the field generally follow while writing papers, there should be some authoritative references and we could pick one of them (e.g. https://physics.nist.gov/cuu/pdf/all.pdf)
