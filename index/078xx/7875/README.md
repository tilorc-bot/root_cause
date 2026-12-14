# 7875: SymPy can't evaluate an easy triple summation that looks complicated

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#7875](https://github.com/sympy/sympy/issues/7875) |
| **State** | open |
| **Labels** | `concrete` |
| **Opened** | 2014-08-16 |
| **Updated** | 2014-08-16 |

## Body

See http://stackoverflow.com/q/25110956/161801. This is the summation:

```
In [81]: var("x1:5")
Out[81]: (x₁, x₂, x₃, x₄)

In [82]: Sum(120*factorial(2*x1)*factorial(2*x2)*factorial(2*x3)*factorial(-2*x1 - 2*x2 - 2*x3 + 10)/(factorial(x1)*factorial(x2)*factorial(x3)*factorial(-x1 - x2 - x3 + 5)),(x3,1,4-x1-x2),(x2,1,3-x1),(x1,1,2))
Out[82]:
  2    -x₁ + 3 -x₁ - x₂ + 4
 ____    ____      ____
 ╲       ╲         ╲
  ╲       ╲         ╲       120⋅(2⋅x₁)!⋅(2⋅x₂)!⋅(2⋅x₃)!⋅(-2⋅x₁ - 2⋅x₂ - 2⋅x₃ + 10)!
   ╲       ╲         ╲      ───────────────────────────────────────────────────────
   ╱       ╱         ╱                  x₁!⋅x₂!⋅x₃!⋅(-x₁ - x₂ - x₃ + 5)!
  ╱       ╱         ╱
 ╱       ╱         ╱
 ‾‾‾‾    ‾‾‾‾      ‾‾‾‾
x₁ = 1  x₂ = 1    x₃ = 1
```

This is what SymPy gives (I left out assumptions because SymPy should figure them out automatically from the fact that the variables are summation indices, but even then, setting the variables as positive and integer only removes the `re`s)

```
In [83]: Sum(120*factorial(2*x1)*factorial(2*x2)*factorial(2*x3)*factorial(-2*x1 - 2*x2 - 2*x3 + 10)/(factorial(x1)*factorial(x2)*factorial(x3)*factorial(-x1 - x2 - x3 + 5)),(x3,1,4-x1-x2),(x2,1,3-x1),(x1,1,2)).doit()
Out[83]:
      2          -x₁ + 3
_____________ _____________
╲             ╲
 ╲             ╲            ⎧    ⎛                                       ┌─  ⎛    1, 3/2    │  ⅈ⋅π⎞                                         ┌─  ⎛1, -x₁ - x₂
  ╲             ╲           ⎪    ⎜2⋅(2⋅x₁)!⋅(2⋅x₂)!⋅(-2⋅x₁ - 2⋅x₂ + 8)!⋅ ├─  ⎜              │ ℯ   ⎟   (2⋅x₁)!⋅(2⋅x₂)!⋅(-2⋅x₁ - 2⋅x₂ + 10)!⋅ ├─  ⎜
   ╲             ╲          ⎪    ⎜                                      2╵ 1 ⎝x₁ + x₂ - 7/2 │     ⎠                                        2╵ 1 ⎝       1/2
    ╲             ╲         ⎪120⋅⎜───────────────────────────────────────────────────────────────── - ──────────────────────────────────────────────────────
     ╲             ╲        ⎪    ⎝                         (-x₁ - x₂ + 4)!                                                       (-x₁ - x₂ + 5)!
      ╲             ╲       ⎪───────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────
       ╲             ╲      ⎪                                                                    x₁!⋅x₂!
        ╲             ╲     ⎪
         ╲             ╲    ⎪                                         -x₁ - x₂ + 4
          ╲             ╲   ⎪                                             ____
           ╲             ╲  ⎨                                             ╲
           ╱             ╱  ⎪                                              ╲       (2⋅x₁)!⋅(2⋅x₂)!⋅(2⋅x₃)!⋅(-2⋅x₁ - 2⋅x₂ - 2⋅x₃ + 10)!
          ╱             ╱   ⎪                                               ╲      ───────────────────────────────────────────────────
         ╱             ╱    ⎪                                     120⋅      ╱                    x₃!⋅(-x₁ - x₂ - x₃ + 5)!
        ╱             ╱     ⎪                                              ╱
       ╱             ╱      ⎪                                             ╱
      ╱             ╱       ⎪                                             ‾‾‾‾
     ╱             ╱        ⎪                                            x₃ = 1
    ╱             ╱         ⎪                                     ────────────────────────────────────────────────────────────────────
   ╱             ╱          ⎪                                                                   x₁!⋅x₂!
  ╱             ╱           ⎩
 ╱             ╱
╱             ╱
‾‾‾‾‾‾‾‾‾‾‾‾‾ ‾‾‾‾‾‾‾‾‾‾‾‾‾
    x₁ = 1        x₂ = 1




 + 11/2 │  ⅈ⋅π⎞⎞
        │ ℯ   ⎟⎟
        │     ⎠⎟
───────────────⎟
               ⎠
────────────────  for (-re(x₁) - re(x₂) + 6 ≥ 0 ∧ -re(x₁) - re(x₂) + 6 < 1) ∨ -re(x₁) - re(x₂) + 6 < 0












                                                       otherwise





In [84]: print(_)
Sum(Piecewise((120*(2*factorial(2*x1)*factorial(2*x2)*factorial(-2*x1 - 2*x2 + 8)*hyper((1, 3/2), (x1 + x2 - 7/2,), exp_polar(I*pi))/factorial(-x1 - x2 + 4) - factorial(2*x1)*factorial(2*x2)*factorial(-2*x1 - 2*x2 + 10)*hyper((1, -x1 - x2 + 11/2), (1/2,), exp_polar(I*pi))/factorial(-x1 - x2 + 5))/(factorial(x1)*factorial(x2)), Or(-re(x1) - re(x2) + 6 < 0, And(-re(x1) - re(x2) + 6 < 1, -re(x1) - re(x2) + 6 >= 0))), (120*Sum(factorial(2*x1)*factorial(2*x2)*factorial(2*x3)*factorial(-2*x1 - 2*x2 - 2*x3 + 10)/(factorial(x3)*factorial(-x1 - x2 - x3 + 5)), (x3, 1, -x1 - x2 + 4))/(factorial(x1)*factorial(x2)), True)), (x2, 1, -x1 + 3), (x1, 1, 2))
```

Playing with that doesn't give much hope. The convergence conditions don't even seem to hold for the given summation limits (but why are there convergence conditions on a finite sum?)

But if you take a look at the original sum, you'll notice that the outer sum is finite! And indeed, the inner sums only depend on variables from the outer sums, so if you evaluate the sums outside in, it is just a computational calculation. Manually evaluating the outer sum reduces it to something that SymPy can do:

```
In [75]: e = 120*factorial(2*x1)*factorial(2*x2)*factorial(2*x3)*factorial(-2*x1 - 2*x2 - 2*x3 + 10)/(factorial(x1)*factorial(x2)*factorial(x3)*factorial(-x1 - x2 - x3 + 5))

In [76]: e2 = Sum(e, (x3,1,4-x1-x2),(x2,1,3-x1)).subs(x1, 1) + Sum(e, (x3,1,4-x1-x2),(x2,1,3-x1)).subs(x1, 2)

In [85]: e2
Out[85]:
  1    -x₂ + 2                                              2    -x₂ + 3
 ____    ____                                              ____    ____
 ╲       ╲                                                 ╲       ╲
  ╲       ╲    1440⋅(2⋅x₂)!⋅(2⋅x₃)!⋅(-2⋅x₂ - 2⋅x₃ + 6)!     ╲       ╲    240⋅(2⋅x₂)!⋅(2⋅x₃)!⋅(-2⋅x₂ - 2⋅x₃ + 8)!
   ╲       ╲   ────────────────────────────────────────      ╲       ╲   ───────────────────────────────────────
   ╱       ╱           x₂!⋅x₃!⋅(-x₂ - x₃ + 3)!          +    ╱       ╱           x₂!⋅x₃!⋅(-x₂ - x₃ + 4)!
  ╱       ╱                                                 ╱       ╱
 ╱       ╱                                                 ╱       ╱
 ‾‾‾‾    ‾‾‾‾                                              ‾‾‾‾    ‾‾‾‾
x₂ = 1  x₃ = 1                                            x₂ = 1  x₃ = 1

In [77]: e2.doit()
Out[77]: 46080
```

