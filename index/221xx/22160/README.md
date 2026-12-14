# 22160: High school geometry solver using the area method

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#22160](https://github.com/sympy/sympy/issues/22160) |
| **State** | open |
| **Labels** | `Enhancement`, `geometry` |
| **Opened** | 2021-09-27 |
| **Updated** | 2021-09-28 |

## Body

SymPy currently have no capability to solve synthetic geometry problems, but there are some known algorithms that can prove or derive formulas of geometric quantities, and can be implemented in the future project. 

Area method is one of them and it uses signed areas and Pythagoras differences to solve geometry problems with term rewriting, which gurantees to terminate because it is always possible to rewrite a geometric quantitity (signed areas or pythagoras differences) involving the constructed points as a geometric quantity that only involves free points, by the rewriting lemmas that were worked in the original texts.

Expression simplification should be utilizied heavily here to guarantee the decidability of rational functions (which is important because some of the elimination lemmas are done conditionally), and also it can control some intermediate expression growth.

I've implemented (a more trivial) version for now that can only handle affine geometries, and not utilizing Pythagoras differerences yet. So the full implementation could have more larger scope than this.

I'd note that one of the implementation difficulty was that the elimination lemmas has conditions that needs recursive calls of area method to be evaluated.
And also the method has some problem that there is no geometric construction that asserts
1. Some three free points are not collinear
2. Some two lines are not parallel

However I think that the original authors had stated that those two conditions are assumed as generally false, although there are some other variants of implementation that the degenerate conditions can be augmented in the middle, but I'm afraid it may rather require backups with boolean satisfiability problems because these degenerate conditions can't be handled by construction.

I also note that this could have the step-by-step capability.

The accepted constructions are 
- `Points(Y1, ...)`
- `LRatio(Y, P, Q, l)`
- `PRatio(Y, R, P, Q, l)`
- `Inter(Y, Line(P, Q), Line(U, V))`
- `Inter(Y, Line(P, Q), PLine(W, U, V))`
- `Inter(Y, PLine(R, P, Q), PLine(W, U, V))`

And the objective can be expressed as an expression 
- `Ratio(A, B, C, D)`
- `Area(A, B, C)`

or any equation/unequality of the expression

<details><summary>Code</summary>
<p>


```python3
from sympy.matrices import Matrix
from sympy.core.symbol import Dummy, Symbol
from sympy.polys.polytools import cancel
from sympy.core.expr import Expr
from sympy.core.basic import Basic
from sympy.logic.boolalg import Boolean
from sympy.core.singleton import S
from sympy.core.relational import Eq, Ne
from sympy.core.compatibility import default_sort_key
from sympy.combinatorics.permutations import _af_parity


class Coll(Boolean):
    pass


class Para(Boolean):
    pass


class Area(Expr):
    r"""Area(A, B, C) -> $\mathcal{S}_{ABC}$"""
    is_real = True


class Ratio(Expr):
    r"""Ratio(A, B, C, D) -> $\frac{\overline{AB}}{\overline{CD}}$"""
    is_real = True


class Line(Basic):
    """Line(A, B) -> Line passing through A and B"""
    def __str__(self):
        A, B = self.args
        return f"line {A}{B}"


class PLine(Basic):
    """PLine(A, B, C) -> Line passing through A and parallel to B and C"""
    def __str__(self):
        A, B, C = self.args
        return f"line passing through {A} and parallel to {B}{C}"


class Points(Basic):
    def __str__(self):
        args_str = ", ".join((str(arg) for arg in self.args))
        return f"Take arbitrary points {args_str}"


class LRatio(Basic):
    r"""$LRatio(Y, P, Q, \lambda)$

    Construct a new point $Y$ on line $PQ$ such that
    $\frac{\overline{PY}}{\overline{PQ}} = \lambda$
    """
    def __str__(self):
        Y, P, Q, l = self.args
        return f"Take a point {Y} on line {P}{Q} such that {P}{Y}/{P}{Q} = {l}"


class PRatio(Basic):
    r"""$PRatio(Y, R, P, Q, \lambda)$

    Construct a new point $Y$ such that
    $\frac{\overline{RY}}{\overline{PQ}} = \lambda$ and $RY \parallel PQ$
    """
    def __str__(self):
        Y, R, P, Q, l = self.args
        return f"Take a point {Y} on a line passing through {R} and parallel to {P}{Q} such that {R}{Y}/{P}{Q} = {l}"


class Inter(Basic):
    r"""$Inter(Y, L1, L2)$ where L1, L2 are either

    - $Line(P, Q)$ and $Line(U, V)$
    - $PLine(R, P, Q)$ and $Line(U, V)$
    - $PLine(R, P, Q)$ and $PLine(W, U, V)$

    Construct a new point $Y$ such that $Y = L1 \cap L2$
    """
    def __str__(self):
        Y, L1, L2 = self.args
        return f"Take a point {Y} as an intersection of {L1} and {L2}"


def match_ABY(G, Y):
    if Y == G.args[0]:
        Y, A, B = G.args
        return A, B, Y
    if Y == G.args[1]:
        B, Y, A = G.args
        return A, B, Y
    if Y == G.args[2]:
        A, B, Y = G.args
        return A, B, Y


def match_AYCD(G, Y):
    if Y == G.args[0]:
        Y, A, D, C = G.args
        return False, A, Y, C, D
    if Y == G.args[1]:
        A, Y, C, D = G.args
        return False, A, Y, C, D
    if Y == G.args[2]:
        D, C, Y, A = G.args
        return True, A, Y, C, D
    if Y == G.args[3]:
        C, D, A, Y = G.args
        return True, A, Y, C, D


def get_geometric_quantities(E):
    if not E.args:
        return set()
    if isinstance(E, (Area, Ratio)):
        return {E}
    return set.union(*(get_geometric_quantities(arg) for arg in E.args))


def expand_quadrilateral_area(objective):
    """Area(A, B, C, D) -> Area(A, B, C) + Area(A, C, D)"""
    subs = {}
    for G in get_geometric_quantities(objective):
        if isinstance(G, Area):
            if len(G.args) == 4:
                A, B, C, D = G.args
                subs[G] = Area(A, B, C) + Area(A, C, D)

    if subs:
        after = objective.xreplace(subs)
        after = _simplify(after)
        return after
    return objective


def simplify_area(objective):
    """
    Area(A, A, A) -> 0
    Area(A, A, B) -> 0
    Area(A, B, A) -> 0
    Area(B, A, A) -> 0
    """
    subs = {}
    for G in get_geometric_quantities(objective):
        if isinstance(G, Area):
            if len(G.args) == 3 and len(set(G.args)) != 3:
                subs[G] = S.Zero
    after = objective.xreplace(subs)
    return after


def simplify_ratio(objective):
    """
    Ratio(A, A, C, D) -> 0
    Ratio(A, B, A, B) -> 1
    Ratio(A, B, B, A) -> -1
    """
    subs = {}
    for G in get_geometric_quantities(objective):
        if isinstance(G, Ratio) and len(G.args) == 4:
            A, B, C, D = G.args
            if A == B:
                subs[G] = S.Zero
            if (A, C) == (B, D):
                subs[G] = S.One
            if (A, C) == (D, B):
                subs[G] = S.NegativeOne
    after = objective.xreplace(subs)
    return after


def uniformize_area(objective):
    """
    - Area(A, C, B) -> -Area(A, B, C)
    - Area(B, A, C) -> -Area(A, B, C)
    - Area(B, C, A) -> Area(A, B, C)
    - Area(C, A, B) -> Area(A, B, C)
    - Area(C, B, A) -> -Area(A, B, C)
    """
    subs = {}
    for G in get_geometric_quantities(objective):
        if isinstance(G, Area) and len(G.args) == 3:
            args = G.args
            args_sorted = sorted(args, key=default_sort_key)
            permutation = [args_sorted.index(arg) for arg in args]
            parity = _af_parity(permutation)
            if parity == 0:
                subs[G] = Area(*args_sorted)
            else:
                subs[G] = -Area(*args_sorted)
    after = objective.xreplace(subs)
    return after


def eliminate_area_lratio(C, objective):
    subs = {}
    for G in get_geometric_quantities(objective):
        if isinstance(G, Area) and isinstance(C, LRatio):
            Y, P, Q, l = C.args
            if Y in G.args and len(G.args) == 3:
                A, B, Y = match_ABY(G, Y)
                subs[G] = l * Area(A, B, Q) + (S.One - l) * Area(A, B, P)
    subs = simplify_subs(subs)
    if subs:
        after = objective.xreplace(subs)
        after = _simplify(after)
        return after
    return objective


def eliminate_area_pratio(C, objective):
    subs = {}
    for G in get_geometric_quantities(objective):
        if isinstance(G, Area) and isinstance(C, PRatio):
            Y, R, P, Q, l = C.args
            if Y in G.args and len(G.args) == 3:
                A, B, Y = match_ABY(G, Y)
                subs[G] = Area(A, B, R) + l * Area(A, P, B, Q)
    subs = simplify_subs(subs)
    if subs:
        after = objective.xreplace(subs)
        after = _simplify(after)
        return after
    return objective


def eliminate_area_inter_line_line(C, objective):
    subs = {}
    for G in get_geometric_quantities(objective):
        if isinstance(G, Area) and isinstance(C, Inter):
            Y, L1, L2 = C.args
            if isinstance(L1, Line) and isinstance(L2, Line):
                P, Q = L1.args
                U, V = L2.args
                if Y in G.args and len(G.args) == 3:
                    A, B, Y = match_ABY(G, Y)
                    subs[G] = (Area(P, U, V) * Area(A, B, Q) + Area(Q, V, U) * Area(A, B, P)) / Area(P, U, Q, V)
    subs = simplify_subs(subs)
    if subs:
        after = objective.xreplace(subs)
        after = _simplify(after)
        return after
    return objective


def eliminate_area_inter_pline_line(C, objective):
    subs = {}
    for G in get_geometric_quantities(objective):
        if isinstance(G, Area) and isinstance(C, Inter):
            Y, L1, L2 = C.args

            if isinstance(L1, Line) and isinstance(L2, PLine):
                L1, L2 = L2, L1

            if isinstance(L1, PLine) and isinstance(L2, Line):
                R, P, Q = L1.args
                U, V = L2.args
                if Y in G.args and len(G.args) == 3:
                    A, B, Y = match_ABY(G, Y)
                    subs[G] = (Area(P, U, Q, R) * Area(A, B, V) - Area(P, V, Q, R) * Area(A, B, U)) / Area(P, U, Q, V)
    subs = simplify_subs(subs)
    if subs:
        after = objective.xreplace(subs)
        after = _simplify(after)
        return after
    return objective


def eliminate_area_inter_pline_pline(C, objective):
    subs = {}
    for G in get_geometric_quantities(objective):
        if isinstance(G, Area) and isinstance(C, Inter):
            Y, L1, L2 = C.args
            if isinstance(L1, PLine) and isinstance(L2, PLine):
                R, P, Q = L1.args
                W, U, V = L2.args
                if Y in G.args and len(G.args) == 3:
                    A, B, Y = match_ABY(G, Y)
                    subs[G] = Area(P, W, Q, R) / Area(P, U, Q, V) * Area(A, U, B, V) + Area(A, B, W)
    subs = simplify_subs(subs)
    if subs:
        after = objective.xreplace(subs)
        after = _simplify(after)
        return after
    return objective


def eliminate_ratio_lratio(C, construction, objective):
    subs = {}
    for G in get_geometric_quantities(objective):
        if isinstance(G, Ratio) and isinstance(C, LRatio):
            Y, P, Q, l = C.args
            if Y in G.args and len(G.args) == 4:
                reciprocal, A, Y, C, D = match_AYCD(G, Y)
                assertion = area_method(construction, Coll(A, P, Q))
                if assertion is S.true:
                    subs[G] = (Ratio(A, P, P, Q) + l) / Ratio(C, D, P, Q)
                else:
                    subs[G] = Area(A, P, Q) / Area(C, P, D, Q)
                if reciprocal:
                    subs[G] = 1 / subs[G]

    subs = simplify_subs(subs)
    if subs:
        after = objective.xreplace(subs)
        after = _simplify(after)
        return after
    return objective


def eliminate_ratio_pratio(C, construction, objective):
    subs = {}
    for G in get_geometric_quantities(objective):
        if isinstance(G, Ratio) and isinstance(C, PRatio):
            Y, R, P, Q, l = C.args
            if Y in G.args and len(G.args) == 4:
                reciprocal, A, Y, C, D = match_AYCD(G, Y)
                assertion = area_method(construction, Coll(A, R, Y))
                if assertion is S.true:
                    subs[G] = (Ratio(A, R, P, Q) + l) / Ratio(C, D, P, Q)
                else:
                    subs[G] = Area(A, P, R, Q) / Area(C, P, D, Q)
                if reciprocal:
                    subs[G] = 1 / subs[G]

    subs = simplify_subs(subs)
    if subs:
        after = objective.xreplace(subs)
        after = _simplify(after)
        return after
    return objective


def eliminate_ratio_inter_line_line(C, construction, objective):
    subs = {}
    for G in get_geometric_quantities(objective):
        if isinstance(G, Ratio) and isinstance(C, Inter):
            Y, L1, L2 = C.args
            if isinstance(L1, Line) and isinstance(L2, Line):
                P, Q = L1.args
                U, V = L2.args
                if Y in G.args and len(G.args) == 4:
                    reciprocal, A, Y, C, D = match_AYCD(G, Y)
                    assertion = area_method(construction, Coll(A, U, V))
                    if assertion is S.true:
                        subs[G] = Area(A, P, Q) / Area(C, P, D, Q)
                    else:
                        subs[G] = Area(A, U, V) / Area(C, U, D, V)
                    if reciprocal:
                        subs[G] = 1 / subs[G]

    subs = simplify_subs(subs)
    if subs:
        after = objective.xreplace(subs)
        after = _simplify(after)
        return after
    return objective


def eliminate_ratio_inter_pline_line(C, construction, objective):
    subs = {}
    for G in get_geometric_quantities(objective):
        if isinstance(G, Ratio) and isinstance(C, Inter):
            Y, L1, L2 = C.args

            if isinstance(L1, Line) and isinstance(L2, PLine):
                L1, L2 = L2, L1

            if isinstance(L1, PLine) and isinstance(L2, Line):
                R, P, Q = L1.args
                U, V = L2.args
                if Y in G.args and len(G.args) == 4:
                    reciprocal, A, Y, C, D = match_AYCD(G, Y)
                    assertion = area_method(construction, Coll(A, U, V))
                    if assertion is S.true:
                        subs[G] = Area(A, P, R, Q) / Area(C, P, D, Q)
                    else:
                        subs[G] = Area(A, U, V) / Area(C, U, D, V)
                    if reciprocal:
                        subs[G] = 1 / subs[G]

    subs = simplify_subs(subs)
    if subs:
        after = objective.xreplace(subs)
        after = _simplify(after)
        return after
    return objective


def eliminate_ratio_inter_pline_pline(C, construction, objective):
    subs = {}
    for G in get_geometric_quantities(objective):
        if isinstance(G, Ratio) and isinstance(C, Inter):
            Y, L1, L2 = C.args
            if isinstance(L1, PLine) and isinstance(L2, PLine):
                R, P, Q = L1.args
                W, U, V = L2.args
                if Y in G.args and len(G.args) == 4:
                    reciprocal, A, Y, C, D = match_AYCD(G, Y)
                    assertion = area_method(construction, Para(A, Y, P, Q))
                    if assertion is S.true:
                        subs[G] = Area(A, U, W, V) / Area(C, U, D, V)
                    else:
                        subs[G] = Area(A, P, R, Q) / Area(C, P, D, Q)
                    if reciprocal:
                        subs[G] = 1 / subs[G]

    subs = simplify_subs(subs)
    if subs:
        after = objective.xreplace(subs)
        after = _simplify(after)
        return after
    return objective


def area_coordinates(O, U, V, objective):
    Gs = get_geometric_quantities(objective)
    if not any(isinstance(G, Area) for G in Gs):
        return objective

    subs = {}
    for G in Gs:
        if isinstance(G, Area):
            A, B, Y = G.args
            subs[G] = Matrix(
                [[Area(O, U, A), Area(O, V, A), 1],
                 [Area(O, U, B), Area(O, V, B), 1],
                 [Area(O, U, Y), Area(O, V, Y), 1]]
            ).det() / Area(O, U, V)

    subs = simplify_subs(subs)
    if subs:
        after = objective.xreplace(subs)
        after = _simplify(after)
        return after
    return objective


def degenerate(C, construction):
    if isinstance(C, LRatio):
        Y, P, Q, l = C.args
        assertion = area_method(construction, Eq(P, Q))
        return assertion

    elif isinstance(C, PRatio):
        Y, R, P, Q, l = C.args
        assertion = area_method(construction, Eq(P, Q))
        return assertion

    elif isinstance(C, Inter):
        Y, L1, L2 = C.args
        if isinstance(L1, Line) and isinstance(L2, Line):
            P, Q = L1.args
            U, V = L2.args
            assertion = area_method(construction, Para(U, V, P, Q))
            return assertion

        if isinstance(L1, Line) and isinstance(L2, PLine):
            L1, L2 = L2, L1

        if isinstance(L1, PLine) and isinstance(L2, Line):
            R, P, Q = L1.args
            U, V = L2.args
            assertion = area_method(construction, Para(U, V, P, Q))
            return assertion

        if isinstance(L1, PLine) and isinstance(L2, PLine):
            R, P, Q = L1.args
            W, U, V = L2.args
            assertion = area_method(construction, Para(U, V, P, Q))
            return assertion


def area_method(construction, objective):
    construction = tuple(construction)

    # Identify all the free points
    free_points = set()
    for C in construction:
        if isinstance(C, Points):
            free_points = free_points.union(set(C.args))

    points = free_points.copy()
    for C in construction:
        points.add(C.args[0])

    # Convert some of the geometric predicates to algebraic predicates
    # TODO This could be extended to expand boolean composites of geometric predicates
    if isinstance(objective, Coll):
        A, B, C = objective.args
        objective = Eq(Area(A, B, C), S.Zero)
    if isinstance(objective, Para):
        A, B, C, D = objective.args
        objective = Eq(Area(A, B, C) - Area(A, B, D), S.Zero)
    if isinstance(objective, Ne):
        A, B = objective.args
        if A in points and B in points:
            X, Y = Dummy('X'), Dummy('Y')
            construction += (Points(X, Y),)
            objective = Ne(Ratio(A, B, X, Y), S.Zero)
            free_points.add(X)
            free_points.add(Y)
    if isinstance(objective, Eq):
        A, B = objective.args
        if A in points and B in points:
            X, Y = Dummy('X'), Dummy('Y')
            construction += (Points(X, Y),)
            objective = Eq(Ratio(A, B, X, Y), S.Zero)
            free_points.add(X)
            free_points.add(Y)

    for i, C in enumerate(reversed(construction)):
        assertion = degenerate(C, construction[:i])
        if assertion is S.true:
            return S.true

        while True:
            old = objective

            objective = eliminate_area_lratio(C, objective)
            objective = eliminate_area_pratio(C, objective)
            objective = eliminate_area_inter_line_line(C, objective)
            objective = eliminate_area_inter_pline_line(C, objective)
            objective = eliminate_area_inter_pline_pline(C, objective)

            objective = eliminate_ratio_lratio(C, construction, objective)
            objective = eliminate_ratio_pratio(C, construction, objective)
            objective = eliminate_ratio_inter_line_line(C, construction, objective)
            objective = eliminate_ratio_inter_pline_line(C, construction, objective)
            objective = eliminate_ratio_inter_pline_pline(C, construction, objective)

            objective = expand_quadrilateral_area(objective)
            objective = _simplify(objective)

            new = objective
            if old == new:
                break

    if len(free_points) >= 3:
        free_points = sorted(free_points, key=default_sort_key)
        O, U, V = free_points[:3]
        objective = area_coordinates(O, U, V, objective)
        objective = _simplify(objective)

    if isinstance(objective, Boolean) and objective is not S.true:
        if not isinstance(objective, Symbol):
            objective = S.false
    return objective


def _cancel(objective):
    if isinstance(objective, (Eq, Ne)):
        return objective.func(cancel(objective.lhs), cancel(objective.rhs))
    return cancel(objective)


def _simplify(objective):
    objective = simplify_area(objective)
    objective = simplify_ratio(objective)
    objective = uniformize_area(objective)
    objective = _cancel(objective)
    return objective


def simplify_subs(subs):
    return {k: _simplify(v) for k, v in subs.items()}

```

</p>
</details>

## Examples
### Menelaus Theorem
```python3
A, B, C = symbols('A B C')
D, E, F = symbols('D E F')
l1, l2 = symbols('lambda_1 lambda_2')

construction = [
    Points(A, B, C),
    LRatio(D, B, C, l1),
    LRatio(E, A, C, l2),
    Inter(F, Line(D, E), Line(A, B))
]
objective = Ratio(A, F, F, B) * Ratio(B, D, D, C) * Ratio(C, E, E, A)

area_method(construction, objective)
```
```python3
A, B, C = symbols('A B C')
D, E, F = symbols('D E F')
X, Y = symbols('X Y')

area_method(
    [
        Points(A, B, C, X, Y),
        Inter(D, Line(B, C), Line(X, Y)),
        Inter(E, Line(A, C), Line(X, Y)),
        Inter(F, Line(A, B), Line(X, Y))
    ],
    Ratio(A, F, F, B) * Ratio(B, D, D, C) * Ratio(C, E, E, A)
)
```

### Ceva's Theroem
```python3
A, B, C = symbols('A B C')
D, E, F = symbols('D E F')
P = Symbol('P')
l1, l2 = symbols('lambda_1 lambda_2')

area_method(
    [
        Points(A, B, C, P),
        LRatio(E, A, C, l1),
        LRatio(F, A, B, l2),
        Inter(P, Line(B, E), Line(C, F)),
        Inter(D, Line(B, C), Line(A, P))
    ],
    Ratio(A, F, F, B) * Ratio(B, D, D, C) * Ratio(C, E, E, A)
)
```
```python3
A, B, C, P = symbols('A B C P')
D, E, F = symbols('D E F')

area_method(
    [
        Points(A, B, C, P),
        Inter(D, Line(B, C), Line(A, P)),
        Inter(E, Line(A, C), Line(B, P)),
        Inter(F, Line(A, B), Line(C, P))
    ],
    Ratio(A, F, F, B) * Ratio(B, D, D, C) * Ratio(C, E, E, A)
)
```

### Pappus Theorem
```python3
A, B, C = symbols('A B C')
A1, B1, C1 = symbols('A1 B1 C1')
P, Q, R = symbols('P Q R')
l1, l2 = symbols('lambda_1 lambda_2')

construction = [
    Points(A, B, A1, B1),
    LRatio(C, A, B, l1),
    LRatio(C1, A1, B1, l2),
    Inter(P, Line(A, B1), Line(A1, B)),
    Inter(Q, Line(A, C1), Line(A1, C)),
    Inter(R, Line(B, C1), Line(B1, C))
]
objective = Coll(P, Q, R)

area_method(construction, objective)
```


## References

1. Chou, S-C & Gao, X-S & Zhang, J-Z. (1994). Machine Proofs in Geometry: Automated Production of Readable Proofs for Geometry Theorems. 10.1142/2196.
2. Chou, Shang-Ching & Gao, Xiao-Shan & Zhang, Jing-Zhong. (2021). Area Method and Automated Reasoning in Affine Geometries. 
