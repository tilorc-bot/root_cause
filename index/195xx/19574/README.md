# 19574: CSE-style simplification of complicated code examples

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#19574](https://github.com/sympy/sympy/issues/19574) |
| **State** | open |
| **Labels** | `simplify` |
| **Opened** | 2020-06-17 |
| **Updated** | 2026-10-16 |

## Body

I don't know if there is already a way to do this with CSE but I've written a function that is useful for simplifying the code used to generate large expressions with repeating parts and I wonder if something like it would be useful to add to sympy.

This kind of thing is particularly useful when ever you have something that comes from the roots of a cubic/quartic since the general formulas for those have many repeating subexpressions. I'm sure there are other useful cases as well.

The code is below but as an example of what the function can do to simplify this solution:
https://github.com/sympy/sympy/blob/c182a9901f5e808f1ff9f641520aeb9c26a7c9ce/sympy/solvers/ode/tests/test_ode.py#L539-L600
Can be simplified to this:
```python
x_1 = -346/(3*(4333/4 + 5*sqrt(70771857)/36)**(1/3)) + 4 + 2*(4333/4 + 5*sqrt(70771857)/36)**(1/3)
x_2 = sqrt(-2*(4333/4 + 5*sqrt(70771857)/36)**(1/3) + 8 + 346/(3*(4333/4 + 5*sqrt(70771857)/36)**(1/3)) + 284/sqrt(x_1))
x_3 = sqrt(-2*(4333/4 + 5*sqrt(70771857)/36)**(1/3) + 8 + 346/(3*(4333/4 + 5*sqrt(70771857)/36)**(1/3)) - 284/sqrt(x_1))
x_4 = sqrt(x_1)
x_5 = x_3/2 - x_4/2 + 1
sol = [
    Eq(x(t), -C1*(2*x_3 - 2*x_4 + 13)*exp(x_5*log(t))
            - C2*(-2*x_3 - 2*x_4 + 13)*exp((-x_3/2 - x_4/2 + 1)*log(t))
            - C3*t**(x_2/2 + x_4/2 + 1)*(2*x_2 + 2*x_4 + 13)
            - C4*t**(-x_2/2 + x_4/2 + 1)*(-2*x_2 + 2*x_4 + 13)),
    Eq(y(t), C1*(x_3 - x_4 + x_5**2 + 14)*exp(x_5*log(t))
            + C2*(-x_3 - x_4 + (-x_3/2 - x_4/2 + 1)**2 + 14)*exp((-x_3/2 - x_4/2 + 1)*log(t))
            + C3*t**(x_2/2 + x_4/2 + 1)*(x_2 + x_4 + (x_2/2 + x_4/2 + 1)**2 + 14)
            + C4*t**(-x_2/2 + x_4/2 + 1)*(-x_2 + x_4 + (-x_2/2 + x_4/2 + 1)**2 + 14))
]
```

The function I wrote is `printsol` below which will interactively factor out subexpressions (type y/n to tell it when to stop).
```python
def solfactor(sol, reps):
    if isinstance(sol, Basic):
        return solfactor([sol])[0]
    elif isinstance(sol, set):
        return set(solfactor(list(sol)))
    elif isinstance(sol, tuple):
        return tuple(solfactor(list(sol)))
    fullsol = Tuple(*(sol + [rhs for _, rhs in reps]))
    sol = Tuple(*sol)
    replacements = fullsol.atoms(Pow, exp, Add, Integral, Mul)

    def count(obj, subobj):
        if obj == subobj:
            return 1
        else:
            return sum(count(arg, subobj) for arg in obj.args)

    counts = {r: (count(fullsol, r), r.count_ops()) for r in replacements}

    possible_reps = sorted([((c-1)*(ops-1), c, ops, r) for r, (c, ops) in
        counts.items()], key=default_sort_key)

    for i, (tot, c, ops, r) in enumerate(possible_reps):
        print(type(r).__name__, '%d ops x %d    = %d' % (ops, c, (ops-1)*(c-1)))

    r = possible_reps[-1][3]
    print(r)
    print('Current ops:', fullsol.count_ops())
    if input('Continue? (y)') not in ('y', ''):
        return list(sol), reps

    n = 0
    while True:
        n += 1
        sym = Symbol('x_%d' % n)
        if not any(sym == symi for (symi, r) in reps):
            break

    sol = sol.xreplace({r: sym})
    reps = [(sym, r)] + [(si, ri.xreplace({r:sym})) for si, ri in reps]

    reps = dict(reps)
    sr = reps.items()
    V = list(reps.keys())
    E = [(s1, s2) for (s1, r1) in sr for (s2, r2) in sr if r1.has(s2)]
    from sympy.utilities.iterables import topological_sort
    order = topological_sort((V, E), key=default_sort_key)
    reps = [(sym, reps[sym]) for sym in order]

    return list(sol), reps

def rebuild(sol, reps):

    def _rebuild(s):
        for sym, r in reps:
            s = s.xreplace({sym:r})
        return s

    return list(_rebuild(s) for s in sol)

def printsol(sol):

    if not isinstance(sol, list):
        sol = [sol]
        islist = False
    else:
        islist = True

    sol_orig = sol

    count = lambda s: sum(si.count_ops() for si in s)
    total_count = lambda: count(sol) + count(rhs for _, rhs in reps)

    reps = []
    while True:
        newsol, newreps = solfactor(sol, reps)
        if newreps == reps:
            break
        sol, reps = newsol, newreps

    assert rebuild(sol, reps) == sol_orig

    reps_reversed = reps[::-1]

    sym_order = [sym for sym, _ in reps_reversed]
    new_syms = [Symbol('_x%d' % n) for n in range(1, len(sym_order)+1)]
    reprep = {sold:snew for sold, snew in zip(sym_order, new_syms)}
    reps_reversed = [(reprep[sym], r.xreplace(reprep)) for sym, r in reps_reversed]
    sol = [s.xreplace(reprep) for s in sol]

    for sym, r in reps_reversed:
        print(sym, '=', repr(r))
    if not islist:
        print('sol =', repr(sol))
    else:
        print('sol = [')
        for s in sol:
            print('    ' + repr(s) + ',')
        print(']')
```
