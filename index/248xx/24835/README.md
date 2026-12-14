# 24835: Solve fails to find solution in underdetermined rational system

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#24835](https://github.com/sympy/sympy/issues/24835) |
| **State** | open |
| **Labels** | `solvers`, `solvers.nonlinsolve`, `solvers.solve` |
| **Opened** | 2023-03-03 |
| **Updated** | 2023-03-05 |

## Body

Originally from SO:
https://stackoverflow.com/questions/75625775/cant-solve-an-equasion-with-sympy

This is 3 equations involving 5 symbols:
```python
import sympy as sp
a, b, c, d, x = sp.symbols('a b c d x')

f = sp.sympify( 'a/b' )
f1 = sp.sympify( 'c/d' )
f2 = sp.sympify( 'a/b - c/d' )

eq = sp.Eq(f,5)
eq1 = sp.Eq(f1,5)
eq2 = sp.Eq(f2, x)

eqs = [eq, eq1, eq2]
```
The equations are:
```python
In [36]: eqs
Out[36]: 
⎡a      c      a   c    ⎤
⎢─ = 5, ─ = 5, ─ - ─ = x⎥
⎣b      d      b   d    ⎦
```
The equations are not literally polynomial but a trivial rearrangement would make them polynomial by multiplying out the denominators.

## Problem 1:

Firstly:
```python
In [37]: solve(eqs, [x])
Out[37]: 
⎧   a⋅d - b⋅c⎫
⎨x: ─────────⎬
⎩      b⋅d   ⎭

In [40]: nonlinsolve(eqs, [x])
Out[40]: ∅
```
Here `nonlinsolve` is correct but `solve` should instead give `[]` (no solutions) because we only have `x` as an unknown and for almost all possible values of the symbolic parameters `a`, `b`, `c` and `d` the first two equations would not be satisfied. This is analogous to e.g.:
```python
In [38]: solve([x, x + a], [x])
Out[38]: []
```
In other words this would have a solution if `a = 0` but `solve` should not presume that a symbolic parameter has any particular value in order to make the system consistent. Of course if `a` is also an unknown then `solve` should find its value to satisfy the equations:
```python
In [39]: solve([x, x + a], [x, a])
Out[39]: {a: 0, x: 0}
```
Somewhere there is some optimistic solving going on in `solve`.

Now if we add two of the symbols to the unknowns so we have 3 equations for 3 unknowns we get correct results:
```python
In [41]: solve(eqs, [x, a, c])
Out[41]: {a: 5⋅b, c: 5⋅d, x: 0}

In [42]: nonlinsolve(eqs, [x, a, c])
Out[42]: {(0, 5⋅b, 5⋅d)}
```

## Problem 2:

We should also get the same when adding `b` and `d` to the unknowns though:
```python
In [44]: solve(eqs, [x, a, b, c, d])
Out[44]: []
```
The previous result clearly shows that the solution could be:
```
{a: 5⋅b, b, c: 5⋅d, d, x: 0}
```
with both `b` and `d` as free parameters.

## Problem 3:

In this case `nonlinsolve` chokes:
```python
In [43]: nonlinsolve(eqs, [x, a, b, c, d])
---------------------------------------------------------------------------
...
~/current/sympy/sympy/sympy/solvers/solveset.py in _solve_using_known_values(result, solver)
   3381                             # deleting the `res` (a soln) since it staisfies
   3382                             # eq of `exclude` list
-> 3383                             result.remove(res)
   3384                     # solution got for sym
   3385                     if not not_solvable:

ValueError: list.remove(x): x not in list
```
That's clearly a bug in `nonlinsolve`.

# Problem 4:

Rewriting as polynomial shouldn't really change the results (apart from denominator handling) but it does:
```python
In [47]: eqs_poly = [eq.rewrite(Add).as_numer_denom()[0] for eq in eqs]

In [48]: eqs_poly
Out[48]: [a - 5⋅b, c - 5⋅d, a⋅d - b⋅c - b⋅d⋅x]

In [49]: solve(eqs_poly, [x, a, b, c, d])
Out[49]: [(x, 0, 0, 5⋅d, d)]
```
This is not the most general solution which should be:
```python
 [(x, 5⋅b, b, 5⋅d, d)]
```
with both `b` and `d` as free parameters. There are other valid ways to write this because `a` could be chosen instead of `b` and/or `c` could be chosen instead of `d` for the free parameters. However the equations cannot imply that any of a, b, c, d are zero so the solution should not specify that.

## Problem 5:

Here `nonlinsolve` gives:
```python
In [50]: nonlinsolve(eqs_poly, [x, a, b, c, d])
Out[50]: {(0, 5⋅b, b, 5⋅d, d), (x, 0, 0, 5⋅d, d), (x, 5⋅b, b, 0, 0)}
```
This is correct but redundant. Here the second and third cases are special cases of the first which is the general solution so ideally only the first case would be returned.

## General case:

In general for this system it is clear that the system is not inconsistent provided each equation has at least one free variable. The expected behaviour should be:

1. If neither `a` or `b` is included in the unknowns then the system is inconsistent since the first equation is not satisfied for almost all possible values of `a` and `b`.
2. If neither `c` or `d` is included in the unknowns then the system is also inconsistent due to the second equation.
3. If at least one of `a` or `b` and one of `c` or `d` is included in the unknowns and at least one other symbol is included in the unknowns to make the third equation satisfiable then we should get some form of the same general solution.
4. There should only ever be one case for the solutions. In principle there could be something to account for denominators being nonzero but without that it should just be a single case.
5. It is not possible to conclude from these equations that any of a, b, c or d is zero so the solution should not specify that they are zero.

Here is a script that tests all combinations of unknowns. If you run the script you will see a lot of output:
```console
$ python t.py 

solve([Eq(a/b, 5), Eq(c/d, 5), Eq(a/b - c/d, x)], (a,))
[]

nonlinsolve([Eq(a/b, 5), Eq(c/d, 5), Eq(a/b - c/d, x)], (a,))
EmptySet

solve([a - 5*b, c - 5*d, a*d - b*c - b*d*x], (a,))
[]
...

solve is WRONG!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
solve([Eq(a/b, 5), Eq(c/d, 5), Eq(a/b - c/d, x)], (a, x))
[{a: 5*b, x: (-c + 5*d)/d}]

nonlinsolve([Eq(a/b, 5), Eq(c/d, 5), Eq(a/b - c/d, x)], (a, x))
EmptySet

solve is WRONG!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
solve([a - 5*b, c - 5*d, a*d - b*c - b*d*x], (a, x))
[{a: 5*b, x: (-c + 5*d)/d}]

nonlinsolve([a - 5*b, c - 5*d, a*d - b*c - b*d*x], (a, x))
EmptySet
...

Failed 54 out of 124
```

```python
from sympy import *
import sympy as sp
a, b, c, d, x = sp.symbols('a b c d x')

f = sp.sympify( 'a/b' )
f1 = sp.sympify( 'c/d' )
f2 = sp.sympify( 'a/b - c/d' )

eq = sp.Eq(f,5)
eq1 = sp.Eq(f1,5)
eq2 = sp.Eq(f2, x)

eqs = [eq, eq1, eq2]
eqs_linear = [eq.rewrite(Add).as_numer_denom()[0] for eq in eqs]

from itertools import chain, combinations, permutations

def powerset(iterable):
    "powerset([1,2,3]) --> () (1,) (2,) (3,) (1,2) (1,3) (2,3) (1,2,3)"
    s = list(iterable)
    return chain.from_iterable(combinations(s, r) for r in range(len(s)+1))

def is_consistent(unknowns):
    if a not in unknowns and b not in unknowns:
        return False
    elif c not in unknowns and d not in unknowns:
        return False
    elif len(unknowns) < 3:
        return False
    else:
        # At least a or b if not both
        # At least c or d if not both
        # At least 3 symbols altogether
        return True

def check_sol(sol, unknowns):
    consistent = is_consistent(unknowns)
    if sol is S.EmptySet:
        sol = []
    elif isinstance(sol, FiniteSet):
        sol = [dict(zip(unknowns, vals)) for vals in sol]
    if not consistent:
        return len(sol) == 0  # should be no solutions
    elif len(sol) != 1:
        return False  # should be only one case
    else:
        [sol] = sol
        if any(sol.get(s) == 0 for s in [a, b, c, d]):
            return False  # should be most general case
        # Otherwise we will assume correct but further checking could be done
        # here...
        return True

syms = [a, b, c, d, x]

solvers = [
    ('solve', lambda e, u: solve(e, u, dict=True)),
    ('nonlinsolve', nonlinsolve),
]

tried = 0
failed = 0

for unknowns in powerset(syms):
    if not unknowns:
        continue  # nonlinsolve chokes on empty unknowns list
    for eqsi in eqs, eqs_linear:
        for name, solver in solvers:
            #for perm in permutations(unknowns):
            # permuting the unknowns does affect when nonlinsolve trips up
            # but otherwise doesn't make any difference.
                tried += 1
                perm = unknowns
                try:
                    sol = solver(eqsi, perm)
                except Exception as e:
                    sol = e
                    success = False
                else:
                    success = check_sol(sol, perm)
                if not success:
                    failed += 1
                print()
                if not success:
                    print(f'{name} is WRONG!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!')
                print(f'{name}({eqsi}, {perm})')
                print(sol)

print('Failed', failed, 'out of', tried)
```
