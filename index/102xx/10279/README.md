# 10279: A fast zero-testing method is needed

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#10279](https://github.com/sympy/sympy/issues/10279) |
| **State** | open |
| **Labels** | `core.evalf`, `matrices`, `simplify` |
| **Opened** | 2015-12-17 |
| **Updated** | 2020-03-08 |

## Body

On occasion it is necessary to test if a symbolic expression is identically zero; for example in the row reduction algorithm `rref` where this issue arose (see #10120). Currently our best method is to apply `simplify` and see whether the expression reduces to zero. This is not ideal as `simplify` is very slow.

Quoting @asmeurer from the above issue:

'Zero equivalence is an impossible problem in general (see Richardson's Theorem). For restricted classes of functions it is computable (e.g., for rational functions). I my opinion the only completely right way to solve this is to have domains for matrices, e.g., a matrix over QQ(x) would only allow rational functions in x with rational number coefficients as its entries. This domain would know how to solve its own zero equivalence, and the most efficient way to do it (with the right representation, zero equivalence becomes trivial).'

This is one possible solution when one knows the domain, though this would be a large task to implement.

The other possible approach which would work less exactly but more generally and which should be easier to implement (and faster?) is to randomly evaluate the expression at several points. This is the approach Mathematica claims to use: 'Zero testing for various functions is done using symbolic transformations and interval-based numerical approximations after random numerical values have been substituted for variables.'

 I envisage such a function first testing for obviously zero or non-zero expressions, then performing minimal simplification to get the expression in a form suitable for numerical evaluation at random values of the symbols involved, using chop=True or some cleverer method to tell if the function is zero. Obviously the issue would be with numerical stability, which is not a problem I have any experience with.

@moorepants 

