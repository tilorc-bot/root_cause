# 16759: Inconsistencies when solving different types of relational expressions

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#16759](https://github.com/sympy/sympy/issues/16759) |
| **State** | open |
| **Labels** | `solvers.solve` |
| **Opened** | 2019-04-30 |
| **Updated** | 2019-05-07 |

## Body

# Goal
I am trying to reformulate simple relational expressions to a standard form that lets me deduce upper- and lower-bounding expressions for symbols.

# Current state
The closest thing to what I want seem to be the `solve` method and friends, however they seem to lack consistency, e.g., the following snippet:

```python
import sympy
from sympy import Symbol, solve, Lt, Le, Eq, Ge, Gt

a = Symbol('a')
b = Symbol('b')
c = Symbol('c')

i = 0
for Rel in Lt, Le, Eq, Ge, Gt:
    expr = Rel(a * b, c)
    for var in [a, b, c]:
        res = solve(expr, var)
        i += 1
        print(f'Case {i}: Solving {expr} for {var} gives {res}!')
```
results in:

    Case 1: Solving a*b < c for a gives a*b < c!
    Case 2: Solving a*b < c for b gives a*b < c!
    Case 3: Solving a*b < c for c gives c > a*b!
    Case 4: Solving a*b <= c for a gives a*b <= c!
    Case 5: Solving a*b <= c for b gives a*b <= c!
    Case 6: Solving a*b <= c for c gives (c < oo) & (c >= a*b)!
    Case 7: Solving Eq(a*b, c) for a gives [c/b]!
    Case 8: Solving Eq(a*b, c) for b gives [c/a]!
    Case 9: Solving Eq(a*b, c) for c gives [a*b]!
    Case 10: Solving a*b >= c for a gives a*b >= c!
    Case 11: Solving a*b >= c for b gives a*b >= c!
    Case 12: Solving a*b >= c for c gives (-oo < c) & (c <= a*b)!
    Case 13: Solving a*b > c for a gives a*b > c!
    Case 14: Solving a*b > c for b gives a*b > c!
    Case 15: Solving a*b > c for c gives c < a*b!

# Expected result
I would like to get a standardized kind of answer, ideally a new relational expression with the variable to be solved for as the left-hand side. 

It is evident that that in some cases, the result will be conditional or it may not be possible to perfom the reformulation.
In the former situation a piecewise representation of different cases might be a sensible return value, while in the latter an Error may be acceptible.

Note that:
1. my desired output already holds for cases 3 and 15
2. cases 6 and 12 are close but for a reason that is not clear to me they include the requirement that `c` be finite; adding `finite=True` in the definition of `c` results in the desired output!
 **This seems like a bug to me**.
3. cases 7, 8 and 9 give the right hand side of my desired output. I can live with that but feel like a method with a consistent interface would be more appropriate. Also appropriate checks may be of interest for cases 7 and 8 to avoud division by 0.
4. The remaining 8 cases do not seem to do anything at all, probably because the solve method is aimed at a different use-case. An important thing to take into account when doing a reformulation in these cases would be the direction of the inequality operators, as this may change when `a` or `b` are negative.

As an example for case 1 (solving `ab < c` for `a`) I would expect the solution to be something like this:
- if b < 0
  a > c/b
- if b == 0
   - if c < 0
      -oo
    - if c == 0
       Error
    - if c > 0
       oo
- if b > 0
   a < c/b

This might be encoded in a Piecewise object:

```python
Piecewise((Gt(a, c/b), Lt(b, 0)), (-oo, And(Eq(b, 0), Lt(c, 0))),
          (oo, And(Eq(b, 0), Gt(c, 0))), (Lt(a, c/b), Gt(b, 0)))
```
resulting in 
![grafik](https://user-images.githubusercontent.com/15340151/56965371-70328380-6b5d-11e9-8711-6a12556e508e.png)

Or in a nested form:
```python
Piecewise((Gt(a, c/b), Lt(b, 0)), (Piecewise((-oo, Lt(c, 0)), (oo, Gt(c, 0))),
          Eq(b, 0)), (Lt(a, c/b), Gt(b, 0)))
```
resulting in 
![grafik](https://user-images.githubusercontent.com/15340151/56965342-5b55f000-6b5d-11e9-97ac-1516f66d7df6.png)

# Summary Question
Is there an existing way to do this sort of thing or am I forced to implement my own routine to provide me with the result?
