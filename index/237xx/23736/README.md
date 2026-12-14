# 23736: Make sure the output of `julia_code` is reasonable and correct.

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#23736](https://github.com/sympy/sympy/issues/23736) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2022-07-07 |
| **Updated** | 2022-07-07 |

## Body

When I fixed the issue #23667 , I found that the output of Julia_code was not quite right at the moment.

The default printer will use the vectorized [`"dot" operator`](https://docs.julialang.org/en/v1/manual/mathematical-operations/#man-dot-operators) to print julia code when use binary operators and the arg is not a number.
For example:
```python
>>> x = Symbol("x")
>>> julia_code(x**10)
'x.^10'
>>> y = Symbol("y")
>>> julia_code(x * y)
'x .* y'
>>> julia_code(x / y)
'x ./ y'
>>> julia_code(x + y)
'x + y'
```

I am not sure if we should use `"dot" operator` on all possible mathematical operations to make sure it is compatible with the vectorization in Julia.

If we do this, probably any mathematical function will have to print a `"dot" operator` that looks a bit strange, although in Julia it is not necessary, for example:

```julia
julia> x = [1 2 3]
1×3 Matrix{Int64}:
 1  2  3

julia> y = [1, 2, 3]
3-element Vector{Int64}:
 1
 2
 3

julia> x * y
1-element Vector{Int64}:
 14

julia> x .* y
3×3 Matrix{Int64}:
 1  2  3
 2  4  6
 3  6  9
```
I think it's up to users to decide whether they want `.*` or `*`, depending on what type x and y are in Julia.
We just need to return a correct and beautiful Julia expression `x * y`, its specific behavior is determined by the user in Julia:
```julia
julia> expr_str = "x * y"
"x * y"

julia> expr = Meta.parse(expr_str)
:(x * y)

julia> x = [1 2 3]
1×3 Matrix{Int64}:
 1  2  3

julia> y = [1, 2, 3]
3-element Vector{Int64}:
 1
 2
 3

julia> eval(expr)
1-element Vector{Int64}:
 14

julia> import Base.*

julia> (*)(mat::Matrix{Int64}, vec::Vector{Int64}) = mat .* vec
* (generic function with 365 methods)

julia> eval(expr)
3×3 Matrix{Int64}:
 1  2  3
 2  4  6
 3  6  9
```
As @moble  said in https://github.com/sympy/sympy/pull/23729#pullrequestreview-1030457781, we can also use `@. `  macro in Julia to give the user the option to make all of the operations in the current expression vectorized, for example:
```python
>>> julia_code(x * y)
'x * y'
>>> julia_code(x * y, vectorized=True)
@. (x * y)
```
