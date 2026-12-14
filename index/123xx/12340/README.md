# 12340: [Discussion] improving _solve_trig in solveset

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#12340](https://github.com/sympy/sympy/issues/12340) |
| **State** | open |
| **Labels** | `solvers.solveset` |
| **Opened** | 2017-03-18 |
| **Updated** | 2020-03-02 |

## Body

After having a brief study on how `trigonometric equations` are solved in `solveset` I came up with the following deductions.

- Simplification for some type of problems has to be done, like:
```
>>> solveset(sin(2*x) + sin(4*x) + sin(6*x) , x, S.Reals)
{2⋅n⋅π | n ∊ ℤ} ∪ {2⋅n⋅π + π | n ∊ ℤ} ∪ ⎨2⋅n⋅π + ─ | n ∊ ℤ⎬ ∪ ⎨2⋅n⋅π - ─ | n ∊
                                        ⎩        2        ⎭   ⎩        2      

  ⎫   ⎧        3⋅π        ⎫   ⎧        3⋅π        ⎫   ⎧        π        ⎫   ⎧ 
 ℤ⎬ ∪ ⎨2⋅n⋅π - ─── | n ∊ ℤ⎬ ∪ ⎨2⋅n⋅π + ─── | n ∊ ℤ⎬ ∪ ⎨2⋅n⋅π - ─ | n ∊ ℤ⎬ ∪ ⎨2
  ⎭   ⎩         4         ⎭   ⎩         4         ⎭   ⎩        4        ⎭   ⎩ 

       π        ⎫   ⎧        5⋅π        ⎫   ⎧        5⋅π        ⎫   ⎧        π
⋅n⋅π + ─ | n ∊ ℤ⎬ ∪ ⎨2⋅n⋅π - ─── | n ∊ ℤ⎬ ∪ ⎨2⋅n⋅π + ─── | n ∊ ℤ⎬ ∪ ⎨2⋅n⋅π - ─
       4        ⎭   ⎩         6         ⎭   ⎩         6         ⎭   ⎩        6

        ⎫   ⎧        π        ⎫
 | n ∊ ℤ⎬ ∪ ⎨2⋅n⋅π + ─ | n ∊ ℤ⎬
        ⎭   ⎩        6        ⎭


This could be simplified to

(n⋅π / 4) ,  (n⋅π ± π/6)

```

- Improving the result of `solveset(sin(x), x)` from `{2⋅n⋅π | n ∊ ℤ} ∪ {2⋅n⋅π + π | n ∊ ℤ}` to just `{n⋅π | n ∊ ℤ}`

- inability to solve nested trignometric expressions [issue#10217](https://github.com/sympy/sympy/issues/10217)
```
>>> eq=cos((sin(x)+1)) - 1
>>> solveset(eq,domain=S.Reals)
ConditionSet(x, Eq(cos(sin(x) + 1) - 1, 0), (-oo, oo))

```

- problems like:

```
>>>  solveset(sin(x)**2 + 1 - 2*sin(x),x )  # raises NotImplementedError
```
**fix:** such problems are the ones that can be converted to polynomial equations(by the principle of Decomposition and Rewriting) and thus solved. For these type of problems we can have an internal call to `solve_decomposition` which solves the problem. (suggestions required)

Above are the issues that current `_solve_trig` of `solveset` faces. 
Previous year @Shekharrajak tried to improve `_solve_trig`, [PR##10733](https://github.com/sympy/sympy/pull/10733), [PR##10898](https://github.com/sympy/sympy/pull/10898), [PR#10713](https://github.com/sympy/sympy/pull/10713) but I guess these problems still prevails. 

This is a discussion rather than an issue that I would like to have, so that I can implement it in a better way. This is also a part  of the [issue#12243](https://github.com/sympy/sympy/issues/12243) that focuses on implementing `transcendental equations`.


