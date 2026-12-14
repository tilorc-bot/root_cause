# 20839: Potential issue with rules of Partial Differentiaion and Chain Rule which use fixed Parameters

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#20839](https://github.com/sympy/sympy/issues/20839) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2021-01-21 |
| **Updated** | 2021-02-08 |

## Body

The exact thing that I am trying to derive symbolically using Sympy can be found [here on page 2](https://www2.atmos.umd.edu/~ekalnay/syllabi/AOSC614/ch2-6-VerticalCoords.pdf) in equations 6.1 and 6.2. In order to fix a parameter before going into a symbolic derivation, I run the following:
`Start by defining the variables`
`from sympy import*`
`s, z = symbols('s z')`
`#And the transform variables`
`n = Function('n')(s,z) #we have to create another variable here for the derivation to work`
`zeta = Function('zeta')(s,z)`
`#And lastly the variable that we are trying to differentiate`
`A = Function('n zeta')(n,zeta)`
`#Lastly we differentiate while keeping a variable constant`
`expr = diff(A, s).subs(n, s) #This should set n to be constant wrt x`

The result is not the same as Equation 6.1. Additionally, trying to obtain 6.2 does not seem to work either. I do know how to derive the desired result by hand, but do not know how to do so in Sympy nor do I know if this is because of limitations to Sympy. Either I did something wrong or this is a limitation with Sympy and as someone who sees equations like this frequently as a Meteorology major, nothing would make me happier than Sympy being able to handle these types of derivations. In the case that this is a limitation, I can provide pictures of the solution to anyone who would like to attempt to make changes to the source code to accommodate for these types of derivations.

Any and all suggestions are appreciated.
