# 6298: Finish implementing density operator/matrix

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#6298](https://github.com/sympy/sympy/issues/6298) |
| **State** | open |
| **Labels** | `Enhancement`, `imported`, `physics.quantum` |
| **Opened** | 2012-03-29 |
| **Updated** | 2024-10-30 |

## Body

```
I have started a solid density matrix implementation in this branch: https://github.com/ellisonbg/sympy/tree/densityop This needs to be finished.  I wanted to record some notes here about what needs to be done.  This is based on some emails over the past month.

There are two directions for the density matrix:

1) General purpose density operator stuff for arbitrary quantum systems.
2) Special purpose density operator stuff for qubits/gates.

For case 1 here are some ideas:

* Representation of the density operator in different bases.  For the
general case this logic should use the representation logic on of
states in the density op itself.  Have a look at our representation
module for details on how that works.
* Implementation of a symbolic Trace sympy.Expr.  This may already exist
in sympy, but I don't know.
* Proper handling of partial trace operations when the states are
TensorProduct instances.
* The ability to apply operators to both the bra and ket in a density op.
* Time evolution equations.

For case 2:

* Probably want a special subclass for density operators w qubits.
* Have a look at the above commit for other ideas.
* Entropy/entanglement measures.
* Specialized partial trace (see above commit).
* Proper handling of states that are TensorProducts of multi qubit states.

And further:

> I did notice that the qapply() does not expand on Density operators.  I was
> guessing any QExpr involving density operators, should result in the final
> state vector represented as a density operator.

Yes, ideally that would be the case, but we have not implemented it.
There are a few ways of handling this that we have thought about.

1) We could expand the density matrix into its tensor product form and
then expand that further until it is a sum of terms that have the form
a|alpha><beta|.  Then qapply would work fine on each of those terms.
The difficulty with that approach is that the final results won't be a
density matrix object - it would be a sum of tensor products.
2) When applying operators to density matrices, the operators need to
act on both the L and R sides.  We could create a special method of
the density op class that applies an operator to the L and R sides.
We would need to think a bit about the best way of integrating that
with the qapply logic we have in place.
```

Original issue for #6298: http://code.google.com/p/sympy/issues/detail?id=3199
Original author: https://code.google.com/u/110706953761515533762/

