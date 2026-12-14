# 28153: [question] How to get list of coordinates and values out of a SparseNDimArray ?

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#28153](https://github.com/sympy/sympy/issues/28153) |
| **State** | open |
| **Labels** | `tensor` |
| **Opened** | 2025-06-16 |
| **Updated** | 2025-07-08 |

## Body

Hi there,

Is there a way to get the coordinates and values of non-zero elements in `ImmutableSparseNDimArray` ?

For example, if I access the `_args` attribute, I get the following tuple (on a given case of mine):

```python3
tensor._args
Out[5]: 
({462: -k_d, 483: -8*sqrt(2)*h_2*n*γ/(3*pi), 486: 8*sqrt(2)*n*(n**2 + 1)/(3*pi), 504: 8*sqrt(2)*h_1*n*γ/(3*pi), 506: -8*sqrt(2)*n*(n**2 + 1)/(3*pi), 546: -32*sqrt(2)*h_5*n*γ/(15*pi), 552: 32*sqrt(2)*n*(n**2 + 4)/(15*pi), 567: 32*sqrt(2)*h_4*n*γ/(15*pi), 572: -32*sqrt(2)*n*(n**2 + 4)/(15*pi), 588: -16*sqrt(2)*h_7*n*γ/(3*pi), 596: 16*sqrt(2)*n*(4*n**2 + 1)/(3*pi), 609: 16*sqrt(2)*h_6*n*γ/(3*pi), 616: -16*sqrt(2)*n*(4*n**2 + 1)/(3*pi), 630: -64*sqrt(2)*h_9*n*γ/(15*pi), 640: 256*sqrt(2)*n*(n**2 + 1)/(15*pi), 651: 64*sqrt(2)*h_8*n*γ/(15*pi), 660: -256*sqrt(2)*n*(n**2 + 1)/(15*pi), 672: k_d, 693: 8*sqrt(2)*h_2*n*γ/(3*pi), 706: 8*sqrt(2)*n*(n**2 + 1)/(3*pi), 714: -8*sqrt(2)*h_1*n*γ/(3*pi), 726: -8*sqrt(2)*n*(n**2 + 1)/(3*pi), [... long list of dictionary entries], 9240: -(hd + 4*k_d*(n**2 + 1) + 4*k_d'*(n**2 + 1))/(a + 4*n**2 + 4)},
 (21, 21, 21))
```

which looks like it except that the dictionary keys are not the coordinates but integers, probably used to index the tensor non-zero elements position in the array. If so, how is this index working ? Is it a robust and uniquely defined index ? Can I use it to reconstruct the coordinates of the non-zero elements in the array.

Thank you in advance,

Jonathan
