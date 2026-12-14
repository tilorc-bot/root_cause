# 27309: additional methods for BooleanFunction

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#27309](https://github.com/sympy/sympy/issues/27309) |
| **State** | open |
| **Labels** | `logic` |
| **Opened** | 2024-11-25 |
| **Updated** | 2026-09-30 |

## Body

After seeing the work in #27303, it seems to me that some additional methods could be added to BooleanFunction (or else functions added to boolalg). The code below is written as functions.

My preference would be to put the logical related functions that are cited below from #27303 here since they have such a strong relationship to logical operations and would appear out of place in any polys file.

### for iterables
```python
def remove_supersets(it):
    """return a list of sets from which supersets are removed.

    Examples
    ========

    >>> from symps.utilities.iterables import remove_supersets
    >>> remove_supersets([{1}, {1, 2}])
    [{1}]
    """
    s = sorted([set(i) for i in it], key=len)
    out = []
    while s:
        sup = []
        for j in range(1, len(s)):
            if s[0] <= s[j]:
                sup.append(j)
        for j in sup[::-1]:
            s.pop(j)
        out.append(s.pop(0))
    return out
```

### additions to BooleanFunction or boolalg
```python
def simpler(expr):
    """Return an expression whose And arguments are free of
    supersets and for which no conjugate pairs appear in any
    And or Or.

    This is a good function to use even for expressions having
    a large number of variables since complete logical
    simplification can be very slow for many variables. To only
    remove conjugate pairs like ``x`` and ``~x`` from arguments,
    use `to_nnf`.

    Examples
    ========

    >>> from sympy import Implies
    >>> from sympy.logic.boolalg import simpler
    >>> from sympy.abc import A, B, C
    >>> simpler(A & B & (A | B) & (~B | ~C))
    A & B & (~B | ~C)
    >>> _.simplify()
    A & B & ~C

    >>> simpler(A & Implies(A,B))
    A & (B | ~A)
    >>> _.simplify(_)
    True
    """
    from sympy.utilities.iterables import remove_supersets
    if not isinstance(expr, BooleanFunction):
        return expr
    def remove_super_from_And(a):
        args, other = sift(a.args, lambda x: isinstance(x, (Or, Symbol, Not)), binary=True)
        args = remove_supersets([set(i.args) if isinstance(i, Or) else {i} for i in args])
        return And(*([Or(*i, evaluate=False) for i in args] + other), evaluate=False)
    # handle negated symbols in same term
    n = to_nnf(expr)
    # remove supersets from args of And
    return n.replace(
        lambda x: isinstance(x, And),
        lambda x: remove_super_from_And(x))


def _cnf2dnf(eqs):
    """Return the dnf form obtained from the cnf args.
    This is different than a mechanical rewriting
    to dnf form in that the result will be consistent with
    input that was free of supersets (though the input need not
    be so).

    Examples
    ========

    >>> from sympy.logic.boolalg import _cnf2dnf as f
    >>> from sympy.abc import a, b, c, x, y

    Any hashable object can be used to represent the factors, e.g.
    ints, symbols, expressions. For ``(a|b) & c```` symbols,
    integers representing the symbols, or expressions could be used:

    >>> f([[x - 1, y], [y + 2]])
    [{y + 2, y}, {y + 2, x - 1}]

    >>> f([[1, 2], [3]])
    [{1, 3}, {2, 3}]

    >>> f([[a, b], [c]])
    [{a, c}, {b, c}]

    These are the arguments for the dnf expression ``a&c | b&c``.
    These sets can also be interpreted as the different factors that
    must be zero to give a solution to the equations ``[a*b=0, c=0]``,
    ``[{a: 0, c: 0}, {b: 0, c: 0}]``.

    Only the subset(s) needed to satisfy the expression are
    returned. For `a & (a|b)`` the set {a, b} will satisfy
    the expression, but the set ``{a}`` is sufficient.    

    >>> f([[1], [1, 2]])
    [{1}]

    """
    # remove equations that are independent of all others
    # and generate the Cartesian product for them
    eqs = [set(i) for i in eqs]
    indep = []
    for i in range(len(eqs)):
        for j in range(len(eqs)):
            if i != j and eqs[i] & eqs[j]:
                # it is dependent
                break
        else:
            indep.append(i)
    if not indep:
        return _dnf(eqs)
    else:
        sets = []
        for t in cartes(*[eqs.pop(i) for i in indep[::-1]]):
            s = set(t)
            for d in _dnf(eqs):
                sets.append(s|d)
        return sets


def _dnf(eqs):
    # convert cnf args, given as a list of sets, to the
    # list of dnf arg sets. This automatically
    # eliminates any supersets present at the start
    if not eqs:
        return [set()]
    elif len(eqs) == 1:
        return [{f} for f in eqs[0]]
    else:
        f = list(eqs[0])[0]
        eqs_f_zero = [_ for _ in eqs if f not in _]
        dnf_f = _dnf(eqs_f_zero)
        if {f} in eqs:
            dnf = [s | {f} for s in dnf_f]
        else:
            eqs_f_nonzero = list(filter(None, [_ - {f} for _ in eqs]))
            dnf_no_f = _dnf(eqs_f_nonzero)
            dnf = dnf_no_f + [s | {f} for s in dnf_f if s not in dnf_no_f]
        return dnf


def dual(x):
    """return expression with And/Or and True/False interchanged.

    Examples
    =======

    >>> from sympy.logic.boolalg import dual
    >>> from sympy.abc import x, y
    >>> dual(x | y)
    x & y
    >>> dual(True)
    False
    """
    if isinstance(x, And):
        return Or(*[dual(i) for i in x.args])
    if isinstance(x, Or):
        return And(*[dual(i) for i in x.args])
    if x == True:
        return S.false
    if x == False:
        return S.true
    return x


def change_form(expr):
    """return opposite form of expression, free of supersets in And arguments, but
    otherwise unsimplified.

    Examples
    ========

    >>> from sympy.logic.boolalg import change_form
    >>> from sympy.abc import x, y
    >>> eq = (x | y) & (x | y | z) & ~x
    >>> change_form(eq)
    (x & ~x) | (y & ~x)

    The naive ``to_dnf``` will be much slower for large expressions
    and does not remove redundant arguments (so produces larger
    expressions).

    >>> to_dnf(eq)
    (x & ~x) | (y & ~x) | (x & y & ~x) | (x & z & ~x) | (y & z & ~x)
    """
    if isinstance(expr, Or):
        return dual(change_form(dual(expr)))
    if isinstance(expr, And):
        args = [set(i.args) if isinstance(i, Or) else {i} for i in expr.args]
        return (Or(*[And(*i, evaluate=False) for i in _cnf2dnf(args)], evaluate=False))
    return expr
```

I am putting these here to see if there are comments about adding these or not. I especially feel that the `simpler` function (though am open to a different name). It should not be expensive to do the basic simplification. (And I wish that we kept `basic_simplify` for such types of simple O(n) type simplifications.)

notes
```
  * boolalg now contains `dual` that converts the dual of a logical expression
  * boolalg now contains a `change_form` that changes the form (cnf<->dnf) quickly while removing redundant clauses
  * boolalg now contains a `simpler` that removes redundant clauses and identifies x,~x in And or Or
```
