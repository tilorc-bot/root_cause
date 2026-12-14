# 14661: Better definition of AccumBounds

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#14661](https://github.com/sympy/sympy/issues/14661) |
| **State** | open |
| **Labels** | `calculus` |
| **Opened** | 2018-04-24 |
| **Updated** | 2019-02-11 |

## Body

I was looking at this behavior:

```
>>> AccumBounds(-oo, oo)*0
AccumBounds(-oo, oo)
```

and I can't figure out if it is correct or not. 

The definitions in the docstring simply indicate that the accumulation bounds are a closed extended real interval and multiplication is done element-wise, ignoring that `0*oo` is not defined. It also doesn't really specify how `AccumBounds*nonAccumBounds` should be defined.  If I think of non-AccumBounds, like just `0` as `AccumBounds(0, 0)`, then the definition makes no sense (what is `0*oo`?). If I think of it as accumulation points of a function that oscillates infinitely largely as x goes to infinity, say, `x*sin(x)`, times 0, then the answer should be 0. Actually, if I think of it it as only an upper bound on the accumulation points, then it is correct, because any function that is defined for large enough x is AccumBounds(-oo, oo). 

I think we need more rigour in our definition of AccumBounds. 

Here are some musings on a possible definition. Let A be the accumulation bounds interval <a, b>. Then A represents the set of all functions `f(x)` whose accumulation points as `x -> oo` are in the closed interval `[a, b]`. That is, `A = {f: f(x) is such that f(x) has accumulation points in [a, b] as x -> oo}` (here `f` varies over all (continuous?) real functions defined for sufficiently large `x`). Define `A*g(x) = g(x)*A` is the accumulation bounds object representing the set `{g*f: f ∈ A}`. Note that this definition gives every accumulation bounds object as a subset of `<-oo, oo>`.  I believe it is well-defined (there might need to be some infimums and supremums in there). We can similarly define `A*B`, as well as other operators (division still has an issue unless you exclude 0).

The issue here is that this really defines "tight" accumulation bounds. What we have in SymPy is a more loose definition, which requires only that AccumBounds(a, b) is a subset of <a, b> (as I defined it above). I'll have to think more on how to flesh out a real definition that represents the `AccumBounds` object we currently have in SymPy. 

Does this seem like it is a good approach? CC @jksuom 
