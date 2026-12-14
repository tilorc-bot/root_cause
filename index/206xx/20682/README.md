# 20682: Better API for diophantine and handling systems

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#20682](https://github.com/sympy/sympy/issues/20682) |
| **State** | open |
| **Labels** | `solvers.diophantine` |
| **Opened** | 2020-12-28 |
| **Updated** | 2024-06-01 |

## Body

The `diophantine` function is useful but is awkward to use e.g.:
https://stackoverflow.com/a/65438529/9450991

It would be much more useful if `diophantine` could:

1. Have a consistent interface with predictable and usable return values
2. Solve systems of diophantine equations
3. Support combining inequalities and equations to produce finite solution sets

I have some example code that builds something more usable based on diophantine below. First let's see what's awkward about diophantine.

In basic interactive usage diophantine seems okay. It works only for a single equation but in possibly several unknowns:
```python
In [2]: diophantine(x**2 + y**2 - 1)
Out[2]: {(-1, 0), (0, -1), (0, 1), (1, 0)}

In [3]: diophantine(x**2 + y**2 + 1)
Out[3]: set()

In [4]: diophantine(x + y**2)
Out[4]: 
⎧⎛  2    ⎞⎫
⎨⎝-t , -t⎠⎬
⎩         ⎭
```
When there are infinitely many solutions diophantine returns solutions that are parametrised in terms of newly created symbols. It would be much more useful if the interface could tell you what those symbols are. They can be found using `free_symbols` (although this wouldn't work if `diophantine` supported systems with parameter symbols in):
```python
In [5]: diophantine(x + y + z)
Out[5]: {(t₀, t₁, -t₀ - t₁)}

In [6]: sol, = diophantine(x + y + z)

In [7]: set().union(*(s.free_symbols for s in sol))
Out[7]: {t₀, t₁}
```
Having access to the symbol objects makes it possible to do things like substitute values for them or solve for their values in inequalities.

The current signature of `diophantine` is
```python
solset = diophantine(equation, param=t, symbols=None)
```
where the idea is that param is used to specify the symbol that will be used when there are infinitely solutions. That doesn't work though because often more than one symbol is needed to parametrise the solution and so diophantine ends up using different symbols like `t0, t1` instead of the provided symbol `t`.

The `symbols` parameter is analogous to calling solve and specifying the unknowns except that symbols not appearing in the equation are essentially ignored:
```python
In [25]: diophantine(x, syms=[x, y, z])
Out[25]: {(0,)}

In [26]: diophantine(x+y, syms=[x, y, z])
Out[26]: {(t₀, -t₀)}

In [27]: diophantine(x+y+z, syms=[x, y, z])
Out[27]: {(t₀, t₁, -t₀ - t₁)}
```
This means that even if we ask to solve for `x`, `y` and `z` the solution may consist of 1-tuples, 2-tuples or 3-tuples depending on the input equation. Worse there is no way to tell which symbol it is that was solved for:
```python
In [28]: diophantine(x, syms=[x, y, z])
Out[28]: {(0,)}

In [29]: diophantine(y, syms=[x, y, z])
Out[29]: {(0,)}
```

It is very common to want to solve systems of diophantine equations but the current implementation doesn't support this:
```python
In [8]: diophantine([x+y, x-y])
---------------------------------------------------------------------------
SympifyError
```

It's also common to want to solve diophantine eqations/systems but with inequality constraints like `x > 0` etc. This can make the otherwise infinite solution sets become finite leading to a more useful representation.

I have implemented a simple solver below that solves all of these problems:
```python
In [30]: diop_new([x**2 + y, y-z], [x, y, z])
Out[30]: 
⎧⎛⎛        2     2⎞             ⎞⎫
⎨⎝⎝-t₀, -t₀ , -t₀ ⎠, (t₀,), (ℤ,)⎠⎬
⎩                                ⎭

In [31]: diop_new([x], [x, y, z])
Out[31]: {((0, t₀, t₁), (t₀, t₁), (ℤ, ℤ))}

In [32]: diop_new([0], [x, y, z])
Out[32]: {((t₀, t₁, t₂), (t₀, t₁, t₂), (ℤ, ℤ, ℤ))}

In [33]: diop_new([1], [x, y, z])
Out[33]: ∅
```
Here the solution is always a FiniteSet of 3-tuples where each 3-tuple consists of

1. Solution expression tuple
2. Parameters
3. Sets from which the parameters are drawn

The length of the solution expression tuple is always the same as the number of unknowns. The parameter symbols are always provided in the returned result. The result may be EmptySet if there are no solutions but EmptySet has an interface that is consistent with FiniteSet.

The sets tuple is useful when combined with inequalities:
```python
In [34]: diop_new([x + y], [x, y])
Out[34]: {((t₀, -t₀), (t₀,), (ℤ,))}

In [35]: diop_new([x + y, x>0], [x, y])
Out[35]: {((t₀, -t₀), (t₀,), ({1, 2, …},))}

In [36]: diop_new([x + y, x>0, y>-3], [x, y])
Out[36]: {((t₀, -t₀), (t₀,), ({1, 2},))}
```
(that last example could be simplified further)

This returns a *set* of 3-tuples because there can be multiple cases each with different parameters e.g.:
```python
In [47]: diop_new([(x + y)*(x**2+y**2-1)], [x, y])
Out[47]: {((-1, 0), (), ()), ((0, -1), (), ()), ((0, 1), (), ()), ((1, 0), (), ()), ((t₀, -t₀), (t₀,), (ℤ,))}
```

It is also possible to get output as a sympy Set:
```python
In [37]: diop_new([x + y], [x, y], as_set=True)
Out[37]: {(t₀, -t₀) | t₀ ∊ ℤ}

In [38]: diop_new([x + y, x>0], [x, y], as_set=True)
Out[38]: {(t₀, -t₀) | t₀ ∊ {1, 2, …}}

In [39]: diop_new([x + y, x>0, y>-3], [x, y], as_set=True)
Out[39]: {(t₀, -t₀) | t₀ ∊ {1, 2}}

In [41]: list(_)
Out[41]: [(1, -1), (2, -2)]
```

Here is the example from the linked SO question:
```python
In [42]: eq1 = x + y + z - 100

In [43]: eq2 = 10*x + 5*y/2 + z/2 - 100

In [44]: diop_new([eq1, eq2, x>0, y>0, z>0], [x, y, z])
Out[44]: {((4⋅t₀ - 100, 500 - 19⋅t₀, 15⋅t₀ - 300), (t₀,), ({26},))}

In [45]: diop_new([eq1, eq2, x>0, y>0, z>0], [x, y, z], as_set=True)
Out[45]: {(4⋅t₀ - 100, 500 - 19⋅t₀, 15⋅t₀ - 300) | t₀ ∊ {26}}

In [46]: list(_)
Out[46]: [(4, 6, 90)]
```
The interface can be improved and so can the implementation.  We should decide on a good interface for `diophantine` that can handle all cases and then consider whether it is necessary to introduce a new function like `solve_integer` or whether it is possible to adapt the old signature (the fact that the old signature does not accept a list of equations makes it possible to extend the signature in a backwards compatible way).

Probably many users would like a function that just returns a set of integer tuples for possible solution values. That should be provided but we have to resist coming up with something that simple by default because it could be really slow when the solution set is large and often the solution set is infinite. Probably other libraries are better at that sort of problem anyway: sympy's goal should be to leverage symbolics in order to handle the cases that benefit from that treatment.

Here is the implementation of `diop_new` shown above:
```python
from sympy import *
from sympy.core.relational import Relational

x, y, z = symbols('x, y, z')

def new_params(exprs, n):
    allsyms = set().union(*(e.free_symbols for e in exprs))
    i = 0
    params = []
    while True:
        if len(params) == n:
            return params
        s = Symbol('t_%d' % i)
        if s not in allsyms:
            params.append(s)
        i += 1

def diop_new(eqs, syms, as_set=False):

    eqs = list(ordered(map(sympify, eqs)))
    equations = []
    relationals = []
    for eq in eqs:
        if isinstance(eq, Expr):
            equations.append(eq)
        elif isinstance(eq, Equality):
            equations.append(eq.lhs - eq.rhs)
        elif isinstance(eq, Relational):
            relationals.append(eq)
        else:
            raise TypeError

    sols = diop_equations(equations, syms)

    sols = renumber_constants(sols, eqs, syms)

    if relationals:
        sols = diop_relational(sols, syms, relationals)

    if as_set:
        sols_sets = [ImageSet(Lambda(params, sol), *sets) for sol, params, sets in sols]
        sols_set = Union(*sols_sets)
        return sols_set
    else:
        return sols

def diop_relational(sols, syms, relationals):
    newsols = set()
    for sol, params, sets in sols:
        if len(params) > 1:
            raise NotImplementedError
        rels = [r.subs(zip(syms, sol)) for r in relationals]
        if And(*rels) is S.false:
            continue
        elif And(*rels) is S.true:
            newsols.add((sol, params, sets))
            continue
        condition = solve(rels, params[0])
        set1 = Intersection(sets[0], condition.as_set())
        param1 = params[0]
        if set1.is_empty is not False:
            if isinstance(set1, (FiniteSet, Range)) and set1.is_finite:
                for s in set1:
                    newsols.add(Tuple(sol.subs(param1, s), (), ()))
            else:
                newsols.add(Tuple(sol, params, Tuple(set1)))
    return FiniteSet(*newsols)

def diop_equations(eqs, syms):
    syms = tuple(syms)
    if not eqs:
        params = new_params(tuple(eqs) + tuple(syms), len(syms))
        tparams = Tuple(*params)
        tsets = (Integers,) * len(tparams)
        return FiniteSet(Tuple(tparams, tparams, tsets))
    else:
        eq, rest = eqs[0], eqs[1:]
        base_sol = diop_equations(rest, syms)
        sols = set()
        for (s, params, sets) in base_sol:
            eqp = eq.subs(zip(syms, s))
            solsp = diop_fix(eqp, params)
            for s2 in solsp:
                s2 = Tuple(*s).subs(zip(params, s2))
                params2 = Tuple(*ordered(s2.free_symbols))
                sets2 = Tuple(Integers) * len(params2)
                sols.add((s2, params2, sets2))
        return FiniteSet(*sols)

def diop_fix(eq, syms):
    if eq == 0:
        sol = tuple(new_params(syms, len(syms)))
        sols = {sol}
        return sols
    free = eq.free_symbols
    sols = diophantine(eq, syms=syms)
    if len(free) == len(syms):
        return sols
    else:
        sols_fixed = set()
        for sol in sols:
            extra = new_params((eq,) + tuple(syms) + sol, len(syms) - len(free))
            solindex = extraindex = 0
            newsol = []
            for sym in syms:
                if sym in free:
                    newsol.append(sol[solindex])
                    solindex += 1
                else:
                    newsol.append(extra[extraindex])
                    extraindex += 1
            sols_fixed.add(tuple(newsol))
        return sols_fixed

def renumber_constants(sols, eqs, syms):
    free = set().union(*(e.free_symbols for e in eqs)) | set(syms)
    params_new = new_params([S(0)], len(syms))
    newsols = set()
    for sol, params, sets in sols:
        params_map = dict(zip(params, params_new))
        newsol = Tuple(*(s.subs(params_map) for s in sol))
        params = Tuple(*(params_map[p] for p in params))
        newsols.add(Tuple(newsol, params, sets))
    return FiniteSet(*newsols)
```
