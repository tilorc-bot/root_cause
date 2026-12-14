# 12389: Normalize and deprecate some names of Matrix methods

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#12389](https://github.com/sympy/sympy/issues/12389) |
| **State** | open |
| **Labels** | `matrices` |
| **Opened** | 2017-03-21 |
| **Updated** | 2019-03-11 |

## Body

At the moment, there are many inconsistencies in the names of the methods of `BaseMatrix`.  For instance, there is `.berkowitz_det()` for computing the determinant using the Berkowitz algorithm and then there is `.det_LU_decomposition()` for doing the same via LU decomposition.

Besides that, I think many of these methods shouldn't be exposed in the API.  In the `det()` case, you can already call `det(method=...)` to compute the determinant using various methods.  I don't know why `det_<method>` or `<method>_det` should also be exposed.

There is also inconsistency when if comes to camel case vs. snake case in things like `cofactorMatrix`.

**Strongly supported changes**

I propose deprecating the following

```
berkowitz_charpoly
berkowitz_det
berkowitz_eigenvals
berkowitz_minors
berkowitz
cofactorMatrix
det_bareis/det_bareiss
det_LU_decomposition
minorEntry
minorMatrix
```

and replacing them with

```
charpoly
cofactor_matrix
det
eigenvals
minor
minor_submatrix
```

All of the public `berkowitz` methods would be gone.  There would be `_eval_det_<method>` methods added that `det` could call internally to do the correct computation.


**Changes I'm not sure about**

There are a lot of matrix decompositions.  These are often named via a sequence of capital letters: LU, QR, LUP, LDU, etc.  I don't know how I feel about making them lower case, though I think they should always be followed by `_` as if they were lower case.

So, we should deprecate

```
LDLdecomposition
LDLsolve
LUdecomposition
LUdecomposition_Simple
LUdecompsotionFF
LUsolve
QRdecomposition
QRsolve
```

and replace them with

```
LDL_decomposition      or       ldl_decomposition
LDL_solve              or       ldl_solve
LU_decomposition       or       lu_decomposition
LU_solve               or       lu_solve
QR_decomposition       or       qr_decomposition
QR_solve               or       qr_solve
```

`LUdecomposition_Simple` and `LUdecompositionFF` should be made private and accessed through keywords in `LU_decomposition`.

**`inv` and friends**

There is also some weirdness with the naming of the inverse methods.  At current there is

```
inv
inv_mod
inverse_ADJ
inverse_GE
inverse_LE
```

I propose keeping `inv` and `inv_mod` and making the others keyword-argument-accessible only.

**Misc others**

There is a strange mix of camel case and abbreviations in 

```
permuteFwd
permuteBkwd
```

I propose replacing those with a single `permute` that takes a keyword `forward`/`forwards` and `backward`/`backwards`.
