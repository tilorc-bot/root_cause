# 17322: Problems in lie_groups

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#17322](https://github.com/sympy/sympy/issues/17322) |
| **State** | open |
| **Labels** | `liealgebras` |
| **Opened** | 2019-08-01 |
| **Updated** | 2019-08-05 |

## Body

I am trying to modify the test coverage and trying to solve the problems of lie_groups.
I found many problems with lie_groups 

1- It is hanging for some of the odes.(issue #16387)

2- In the method of lie_group, we have to check and find that variable is separable or not and if separable we are using the results. But sometimes `separatevars` failed so due to this we are not able to get the solution.

https://github.com/sympy/sympy/blob/de0a1a72e45bf1ead69b527a2c798e59372758e2/sympy/solvers/ode.py#L5846
eg- 

```
In [21]: eq = x*f(x).diff(x) - f(x)*( x*log(x**2/f(x)) + 2)                     

In [22]: eq                                                                     
Out[22]: 
             ⎛     ⎛  2 ⎞    ⎞     
  d          ⎜     ⎜ x  ⎟    ⎟     
x⋅──(f(x)) - ⎜x⋅log⎜────⎟ + 2⎟⋅f(x)
  dx         ⎝     ⎝f(x)⎠    ⎠     
```

During the process, we are getting the following equation for separation-

```
In [23]: (r*log(r**2*exp(-s*exp(-r))) + r*log(exp(s*exp(-r))) + 2)*exp(r)/r     
Out[23]: 
⎛     ⎛        -r⎞        ⎛    -r⎞    ⎞   
⎜     ⎜ 2  -s⋅ℯ  ⎟        ⎜ s⋅ℯ  ⎟    ⎟  r
⎝r⋅log⎝r ⋅ℯ      ⎠ + r⋅log⎝ℯ     ⎠ + 2⎠⋅ℯ 
──────────────────────────────────────────
                    r                     

```

but `separatevars` is not able to separate it and it is separable.


3- Sometime in the code -https://github.com/sympy/sympy/blob/de0a1a72e45bf1ead69b527a2c798e59372758e2/sympy/solvers/ode.py#L5835

We are getting no solution (`sol = []`)

so in the line https://github.com/sympy/sympy/blob/de0a1a72e45bf1ead69b527a2c798e59372758e2/sympy/solvers/ode.py#L5839

we are accessing the `sol[0] `so it is raising an IndexError problem.


I have gone through the problems of lie_groups and I fond this type of problem.
I am trying to solve the problems but I think for these type of problems I need to discuss it with you.
