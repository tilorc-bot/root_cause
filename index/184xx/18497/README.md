# 18497: Add ElementOf and ArbitraryConstant symbols

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#18497](https://github.com/sympy/sympy/issues/18497) |
| **State** | open |
| **Labels** | `sets`, `solvers`, `solvers.diophantine`, `solvers.dsolve`, `solvers.dsolve.constantsimp`, `solvers.solve`, `solvers.solveset` |
| **Opened** | 2020-01-28 |
| **Updated** | 2020-03-06 |

## Body

I have two different ideas here that are related in that they could share a lot their implementation. Perhaps having just one is useful.

The first is that I think it would be good to create an `ElementOf` symbol type that represents an element of a particular `Set` e.g.:
```python
>>> x = ElementOf('x', Reals)
>>> x.is_real
True
>>> y = ElementOf('x', Interval(1, 2))
>>> y.is_positive
True
```
The idea is that this forms a connection between sets and expressions that you can use as a more powerful way of expressing some "assumptions" about an expression. The new assumptions could be taught to recognise this for more complicated queries and perhaps some other operations could work like
```python
>>> y in Reals
True
>>> Eq(y, 3)
False
```
The `ElementOf` instances represent some symbol with the knowledge that it is an element of some set so like `Symbol` they have
```python
>>> ElementOf('x', Reals) == ElementOf('x', Reals)
True
```

That last result would not hold in the case of `ArbitraryConstant`. The idea of this class is that it is used in the return from solvers like `dsolve`. We currently have e.g.:
```julia
In [5]: dsolve(f(x).diff(x))
Out[5]: f(x) = C₁

In [6]: diophantine(x**2 + y**2 - z**2)
Out[6]: 
⎧⎛        2    2   2    2⎞⎫
⎨⎝2⋅p⋅q, p  - q , p  + q ⎠⎬
⎩                         ⎭

In [15]: diophantine(x+2*y)
Out[15]: {(2⋅t₀, -t₀)}

In [14]: solve([x*y**2, z+y], [x,y,z])
Out[14]: [(0, -z, z), (x, 0, 0)]

In [9]: nonlinsolve([x+y], [x,y])
Out[9]: {(-y, y)}
```
I think that in all these cases it would be better to return a symbol that is registered as being a member of a particular set and that is explicitly identified as an arbitrary constant. These would be symbols similar to `ElementOf` except they function as `Dummy` symbols under comparison e.g.:
```julia
>>> ArbitraryConstant('C1', Complexes) == ArbitraryConstant('C1', Complexes)
False
```
These need to compare unequal like `Dummy` because e.g. two distinct integration constants are not equal just because they have the same name (there are bugs in dsolve as a result of not using `Dummy` for this #16902).

Having a dedicated class for arbitrary constants would make it clear how to extract arbitrary constants from an expression (`sol.atoms(ArbitraryConstant)`). This would also make it possible to have a more generic version of `constantsimp`. Currently in the `ode` module integration constants are usually identified by `sol.free_symbols - eq.free_symbols`. That means that e.g. the signature of `constantsimp` is `constantsimp(expr, constants)` because it needs to be told what the constants are. The functions like `odesimp` that tell it this need to have access to the original ODE to figure out which symbols are the constants.

An `ArbitraryConstant` class would also provide a natural place for API that generates arbitrary constant symbols e.g. `ArbitraryConstant.get_numbered_symbols('C', Reals)[:4]` could give 4 numbered symbols.

Having `ArbitraryConstant` would help in translating the output of solveset to expression form because it means that any `ImageSet` can be carried over as:
```
ImageSet(f, SomeSet) -> f(ArbitraryConstant('x', SomeSet))
```
That would make it possible to write a wrapper around solveset that could translate from the current output to something more usable. There could be a function like `solveset_expression` below:
```julia
In [4]: solveset(sin(x)-S.Half)
Out[4]: 
⎧        5⋅π        ⎫   ⎧        π        ⎫
⎨2⋅n⋅π + ─── | n ∊ ℤ⎬ ∪ ⎨2⋅n⋅π + ─ | n ∊ ℤ⎬
⎩         6         ⎭   ⎩        6        ⎭

In [7]: solveset_expression(sin(x)-S.Half)
Out[7]: 
⎡        5⋅π          π⎤
⎢2⋅n⋅π + ───, 2⋅n⋅π + ─⎥
⎣         6           6⎦
```
Specifically `ArbitraryConstant` would make it possible to translate any union of `Imageset`s into a list of expressions without losing any information. The expression form is much more useful than the `ImageSet` form as you can do subsequent things like substitute it into other expressions. You would also be able to convert back from the list of expressions to a `Set` again.

I think that `ArbitraryConstant` is needed. I also see the theoretical use for `ElementOf` but I'm not sure right now what I would use it for. If we had both though then they could share almost all of their implementation e.g.:
```python
    def _eval_is_real(self):
        return fuzzy_bool(self.fromset.is_subset(Reals))
```
