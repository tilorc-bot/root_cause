# 19455: Colliding op_priorities

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#19455](https://github.com/sympy/sympy/issues/19455) |
| **State** | open |
| **Labels** | `core` |
| **Opened** | 2020-05-28 |
| **Updated** | 2020-06-01 |

## Body

In this wiki [page](https://github.com/sympy/sympy/wiki/op_priority), we have a list of classes which define `_op_priority` and their values.


| class | _op_priority |
|:-----:|:------------:|
| `Expr` | 10.0 |
| `Poly` | 10.001 |
| `ImmutableDenseMatrix` | 10.001 |
| `matrices.common.MatrixArithmetic` | 10.01 |
| `matrices.dense.DenseMatrix` | 10.01 |
| `AccumBounds` | 11.0 |
| `logic.boolalg.BooleanAtom` | 11 |
| `MatrixExpr` | 11.0 |
| `Quaternion` | 11.0 |
| `sets.setexpr` | 11.0 |
| `tensor.array.ndim_array.ImmutableNDimArray` | 11.0 |
| `tensor.tensor.TensExpr` | 12.0 |
| `vector.Vector` | 12.0 |
| `vector.VectorZero` | 12.1 |
| `vector.Dyadic` | 13.0 |
| `vector.DyadicZero` | 13.1 |
| `physics.units.Dimensions`| 13.0 |
| `physics.units.prefixes.Prefix`| 13.0 |
| `series.sequences.SeqBase` | 15 |
| `holonomic.DifferentialOperator` | 20 |
| `holonomic.HolonomicFunction` | 20 |
| `holonomic.RecurrenceOperator` | 20 |

As we can see, some classes collide with each other and some are ill-ordered. For example, `Dimensions` has higher priority than `VectorZero` while being lower than `DyadicZero`, which can be problemetic if we want to introduce a vector whose coefficients have dimensions.

I think each module should have unique integer for its classes, who are ordered by their decimals.
