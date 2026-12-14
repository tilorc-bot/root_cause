# 7330: Tensor module - permutation symmetry and pattern matching/unification

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#7330](https://github.com/sympy/sympy/issues/7330) |
| **State** | open |
| **Labels** | `tensor` |
| **Opened** | 2014-03-24 |
| **Updated** | 2019-04-08 |

## Body

I open this issue to point out the problems in using pattern matching with the current tensor module, and to propose some internal refactory of how data are stored into `TensMul` objects.

The main problem is that most objects store in their args trees much information, i.e. the symmetry of indices and symmetry of tensors, as well as the index type information.

Commutation symmetry in the tensor module provides:
- commutation rules (i.e. positions which can be freely swapped without altering the expression).
- anticommutation rules (i.e. position requiring a minus sign to be added to the parent when those positions are swapped, to retain the equivalence of the expression).
- no commutation.

Given many positions, the compositions of multiple commutation and anti-comumutation rules can lead to a great number of equivalent expressions. The Butler-Portugal canonization algorithm provides a way to verify if two permuted expressions are equivalent.

Usual SymPy expressions only have a commutative part and a non commutative part. This can be thought of as a very special case of the more general permutation symmetry implemented in the tensor module.

Current objects in `sympy.tensor.tensor`:
- TensorHead, represents tensors without indices (contains index types and index symmetries).
- TensMul, represents a tensor with indices and/or a product of tensors with indices.
- TensAdd, sum of TensMul objects.

Both TensorHead and TensAdd objects have a satisfactory args tree representation. When it comes to `TensMul`, the args tree is unnatural, as it contains all tensors, indices and symmetry groups, in a way that does not correspond to the printed hierarchy. This is a problem to perform various kinds of pattern matching.

Here is how the representation for a `TensMul` containing just one `TensorHead` looks like:

```
>>> GammaMatrix(mu, i0, i1)
gamma(mu, i0, i1)

>>> srepr(GammaMatrix(mu, i0, i1))
"TensMul(Integer(1), Tuple(GammaMatrixHead(Symbol('gamma'), TensorType(Tuple(TensorIndexType(Symbol('LorentzIndex'), Integer(0)), TensorIndexType(Symbol('DiracSpinorIndex'), Integer(0)), TensorIndexType(Symbol('DiracSpinorIndex'), Integer(0))), TensorSymmetry(Tuple(), Tuple(Permutation([0, 1, 2, 3, 4])))))), Tuple(TensorIndex(Symbol('mu'), TensorIndexType(Symbol('LorentzIndex'), Integer(0)), Integer(1)), TensorIndex(Symbol('i0'), TensorIndexType(Symbol('DiracSpinorIndex'), Integer(0)), Integer(1)), TensorIndex(Symbol('i1'), TensorIndexType(Symbol('DiracSpinorIndex'), Integer(0)), Integer(1))))"
```

There are two kinds of permutation symmetry information: the objects permutation inside a `TensMul` and the permutation group for indices. The tensor permutation is already carried out by an external container, while the tensor index permutation info is stored inside the `TensMul` object.

The point is, is it good to store the index symmetry information inside a `TensMul` object, or is it better an approach by an assumptions system? A possible alternative is a dict-like structure to map the `TensMul` to their index permutation structure.

The pattern matching does not work because the tensor object construction does not allow wilds as their arguments. This could be changed, but there is unification which works in some cases.

Unification recognizes position indices, but it ignores the current complicated symmetry/permutation structure. 

```
>>> unify(A(i, j), B(i, k), {}, variables=[B, k])
```

It would be nice to let an expression like the one below work, assuming both `A` and `B` are symmetric (i.e. their indices can be switched):

```
>>> unify(A(i, j), B(k, i), {}, variables=[B, k])
```

The current algorithm for tensor canonicalization is the Butler-Portugal algorithm, can such an algorithm be ported to the unify/pattern maching modules?

I understand it is difficult to optimize pattern matching for commutative arguments, and probably adding arbitrary commutation symmetries will make this efficiency nearly impossible. In any case, this is not a priority, as many workarounds can be thought, especially in simple cases of Quantum Field Theory, where tensors not a too complication index structure.

Points to discuss:
1. Can this permutation symmetry structure be brought to sympy `Expr` ?
2. If point 1 is rejected, should `TensMul` be refactored to store symmetry information externally (like the new assumptions)?
3. Can the unify/pattern matching of sympy add support for the generalized permutation symmetry of tree arguments to match equivalent expressions?

