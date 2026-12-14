# 6220: warning MatMul is a pseudo-Mul

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#6220](https://github.com/sympy/sympy/issues/6220) |
| **State** | open |
| **Labels** | `Bug`, `imported`, `matrices.expressions` |
| **Opened** | 2012-03-02 |
| **Updated** | 2021-11-19 |

## Body

Not sure what to call it exactly, but whatever has been done to define special behaviors for Matrix elements is going to cause some problems. Here is one symptom:
```
    >>> from sympy import MatrixSymbol, symbols
    >>> n, m, l = symbols('n m l')
    >>> A = MatrixSymbol('A', n, m)
    >>> B = MatrixSymbol('B', m, l)
    >>> C = MatrixSymbol('C', n, l)
    >>> (2*A*B).as_independent(B)
    (1, 2*A*B)
```
That should have been `(2*A, B)` but the as_independent routine does checks like `if self.func is Add`; although self.is_Add is True (because that attribute is defined for MatMul) the func is not a Mul so the routine's path for Muls is not followed.
```
    >>> type(2*A*B)
    <class 'sympy.matrices.expressions.matmul.MatMul'>
    >>> (2*A*B).is_Mul
    True
    >>> (2*A*B).func is Mul
    False
    >>>
```
So here is a case where we have a non-trivial difference between isinstance(foo, Mul) and foo.is_Mul. Any code for expr through which this pseudo-Mul passes will fail any test that uses the func attribute instead of the is_Mul attribute. I'm not sure what the best thing to do, here, is.

The first thought is that perhaps Mul.flatten and Add.flatten could sift terms and send them off to _eval_flatten routines:

    d = sift(sequence, lambda x: x.func)
    new_sequence = []
    for f, terms in d.items():
        new_sequence.append(f._eval_flatten(terms))
    make_it_canonical(new_sequence)
    return new_sequence

That way, for example, a collection of I's would be passed off for processing to ImaginaryUnit and the gauntlet of little tests that it would have had to go through in the flatten routine would be avoided (or at least handled behind the scenes by Python's machinery for finding the right _eval_flatten routine).

/c

Original issue for #6220: http://code.google.com/p/sympy/issues/detail?id=3121
Original author: https://code.google.com/u/117933771799683895267/

