# 22379: How to get sympy to give solutions with smaller coefficients

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#22379](https://github.com/sympy/sympy/issues/22379) |
| **State** | open |
| **Labels** | `solvers.diophantine` |
| **Opened** | 2021-10-28 |
| **Updated** | 2023-11-08 |

## Body

(This is essentially the same as https://stackoverflow.com/questions/69707034/how-to-get-sympy-to-give-solutions-with-smaller-coefficients . Reproduced with permission.)

Consider the following example Diophantine equation

    -118w + 989x + 918y  -512z == 0

You can solve this in sympy with:

    import sympy
    from sympy.solvers.diophantine import diophantine 
    w, x, y, z = sympy.symbols('w x y z')
    diof = list(diophantine(-118*w + 989*x + 918*y  -512*z))[0]
    print(diof)

which gives:

    (t_0, 118*t_0 + 2*t_1, 1690468*t_0 + 28937*t_1 + 256*t_2, 3031184*t_0 + 51887*t_1 + 459*t_2)

Explanation: This solution allows you to pick three integers t_0, t_1, t_2 freely and from there you can compute the values of w, x, y, z.

This is fine except the coefficients are always much larger than they need to be.  If you solve the same system in Mathematica you get:

    w = w, x = 2*c_2, y = 9*c_2 + 256*c_3 + 81*w, z = 20*c_2 + 459*c_3 + 145*w, c_2 element Z and c_3 element Z

or:

[![enter image description here][1]][1]

This corresponds to `{c_2: t_1 + 59*w, c_3: 113*t_1 + t_2 + 6601*w, t_0: w}`

Is it possible to get sympy to give solutions to linear Diophantine equations with similarly small coefficients?

  [1]: https://i.stack.imgur.com/M6E8p.png
