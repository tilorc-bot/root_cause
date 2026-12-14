# 19692: a bug in plotting with the plot3D function

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#19692](https://github.com/sympy/sympy/issues/19692) |
| **State** | open |
| **Labels** | `plotting` |
| **Opened** | 2020-07-03 |
| **Updated** | 2020-07-03 |

## Body

`import sympy as sp`
`from sympy.plotting import plot3d`
`q=sp.Symbol('q')`
`k=sp.Symbol('k')`
`z=abs(-0.5*sp.erf(0.707106781186548*k*(1 - 0.5*q)) - 1.0*sp.erf(0.707106781186548*k*(2 - 0.5*q)) - 1.0*sp.erf(0.707106781186548*k*(3 - 0.5*q)) - 1.0*sp.erf(0.707106781186548*k*(4 - 0.5*q)) - 0.5*sp.erf(0.707106781186548*k*(5 - 0.5*q)) + 1.0*sp.erf(0.707106781186548*k*(0.5*q + 1)) + 1.0*sp.erf(0.707106781186548*k*(0.5*q + 2)) + 1.0*sp.erf(0.707106781186548*k*(0.5*q + 3)) + 1.0*sp.erf(0.707106781186548*k*(0.5*q + 4)))`
`plot3d(z,(q,0,1),(k,0,10),title=u'graph',xlabel='q',ylabel='k')`

When I'm dealing with the above complex function, I can get a 3D diagram, but there's an error report 'warnings.warn('The evaluation of the expression is'
UserWarning: The evaluation of the expression is problematic. We are trying a failback method that may still work. Please report this as a bug.'
So i did .   :P
