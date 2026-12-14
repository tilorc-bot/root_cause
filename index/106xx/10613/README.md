# 10613: Solving a cubic, TypeError, can not determine truth value of...

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#10613](https://github.com/sympy/sympy/issues/10613) |
| **State** | open |
| **Labels** | `floats`, `polys` |
| **Opened** | 2016-02-17 |
| **Updated** | 2019-03-20 |

## Body

Greetings, 

I am running sympy (0.7.6.1) in Python 3.   When I ask sympy to solve for the roots of a single-variable cubic polynomial with complex coefficients, sympy crashes with a rather strange error:

`TypeError: cannot determine truth value of 1/2 + 2*(-3*2**(2/3)/8 + 3*2**(2/3)*sqrt(3)*I/8)**3/27 < 0`

I am calling sympy.solve( p, x ) 

where p is the polynomial:

`2*x**3 - 3*z*x**2 + 1` 

and z is the sympy complex number

`2**(2/3)/4 - 2**(2/3)*sqrt(3)*I/4`

I have seen similar issues like this recorded here but they appear fairly old, and they are marked as if they are dealt with, such as Issue 8438.  

It appears as if the code for dealing with roots of cubics might sometimes assume the coefficients are real? 

