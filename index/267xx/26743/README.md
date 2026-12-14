# 26743: Automatic simplification of expressions involving `AlgebraicNumber`

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#26743](https://github.com/sympy/sympy/issues/26743) |
| **State** | open |
| **Labels** | `core.numbers`, `polys` |
| **Opened** | 2024-06-26 |
| **Updated** | 2024-06-27 |

## Body

SymPy has an algebraic number type that can represent an algebraic number as an element of a number field. Elements of a number field can be represented as polynomial functions of a primitive element:
```python
In [10]: AlgebraicNumber(cbrt(3), [2, 3, 4])
Out[10]: 
       2/3     3 ___
4 + 2⋅3    + 3⋅╲╱ 3 
```
This is analogous to the lower level algebraic number `ANP` representation:
```python
In [11]: K = QQ.algebraic_field(cbrt(3))

In [12]: K.from_sympy(AlgebraicNumber(cbrt(3), [2, 3, 4]))
Out[12]: ANP([2, 3, 4], [1, 0, 0, -3], QQ)
```
The advantage of the `ANP` representation is that all elements of the number field can be represented canonically as a polynomial function of the generator of the field. All operations like `+`, `-`, `*`, `/` and also `**2` etc can be reduced to canonical form:
```python
In [13]: a = K.from_sympy(AlgebraicNumber(cbrt(3), [2, 3, 4]))

In [14]: a
Out[14]: ANP([2, 3, 4], [1, 0, 0, -3], QQ)

In [15]: a**2
Out[15]: ANP([25, 36, 52], [1, 0, 0, -3], QQ)

In [16]: a + 1
Out[16]: ANP([2, 3, 5], [1, 0, 0, -3], QQ)

In [17]: (a + 1)/a
Out[17]: ANP([1, 0, -1], [1, 0, 0, -3], QQ)

In [18]: a**-1
Out[18]: ANP([1, 0, -2], [1, 0, 0, -3], QQ)
```
It seems like SymPy's `AlgebraicNumber` type is intended to be analogous to Mathematica's:
https://reference.wolfram.com/language/ref/AlgebraicNumber.html
https://reference.wolfram.com/language/tutorial/AlgebraicNumberFields.html

However the SymPy version of `AlgebraicNumber` does not serve the same purpose as the Mathematica one which is to reduce expressions to a canonical form like the elements of `QQ.algebraic_field(cbrt(2))`. Instead we have:
```python
In [19]: a = AlgebraicNumber(cbrt(3), [2, 3, 4])

In [20]: a
Out[20]: 
       2/3     3 ___
4 + 2⋅3    + 3⋅╲╱ 3 

In [21]: a**2
Out[21]: 
                      2
⎛       2/3     3 ___⎞ 
⎝4 + 2⋅3    + 3⋅╲╱ 3 ⎠ 

In [22]: a / 3
Out[22]: 
       2/3     3 ___
4 + 2⋅3    + 3⋅╲╱ 3 
────────────────────
         3          

In [23]: a + 1
Out[23]: 
           2/3     3 ___
1 + 4 + 2⋅3    + 3⋅╲╱ 3 
```
Would it make sense for these operations to simplify automatically and reduce to a canonical number field representation?

In Mathematica the main reason to create an `AlgebraicNumber` is so that expressions involving them simplify to a canonical form.
