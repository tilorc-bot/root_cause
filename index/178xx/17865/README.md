# 17865: dsolve error on piecewise expression

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#17865](https://github.com/sympy/sympy/issues/17865) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2019-11-09 |
| **Updated** | 2019-11-09 |

## Body

I have the following code to solve an ODE involving a piecewise expression:

    import sympy as sp

	t = sp.symbols('t', real=True, nonnegative=True)
	n = sp.symbols('n', integer=True, nonnegative=True)
	c_n = sp.symbols('c_n', cls=sp.Function)

	q_proj = sp.Piecewise(
	    (sp.Integer(1)/2, sp.Eq(n, 0)),
	    (sp.cos(n*sp.pi/3), True),
	)

	diff_eq = sp.piecewise_fold(c_n(t).diff(t) + c_n(t) - q_proj)
	diff_soln = sp.dsolve(diff_eq, c_n(t))
	sp.pprint(diff_soln)

When I run this with Sympy 1.4 in Python3.6, I get an error with the following traceback:

    Traceback (most recent call last):
      File "/home/crepegoat/Documents/sympy_bug.py", line 13, in <module>
        diff_soln = sp.dsolve(diff_eq, c_n(t))
      File "/usr/local/lib/python3.6/dist-packages/sympy/solvers/ode.py", line 675, in dsolve
        return _helper_simplify(eq, hint, hints, simplify, ics=ics)
      File "/usr/local/lib/python3.6/dist-packages/sympy/solvers/ode.py", line 700, in _helper_simplify
        sols = solvefunc(eq, func, order, match)
      File "/usr/local/lib/python3.6/dist-packages/sympy/solvers/ode.py", line 5837, in ode_lie_group
        sol = sol[0]
    IndexError: list index out of range


But if I specify instead that `n` is _strictly positive_ (effectively removing one of the piecewise branches), it successfully computes this solution:

                -t      ⎛π⋅n⎞
    cₙ(t) = C₁⋅ℯ   + cos⎜───⎟
                        ⎝ 3 ⎠

Similarly, the solution for the original problem (with `n` being merely nonnegative) should be the piecewise expression:
- for n=0: C_1*e^(-t) + 1/2
- for n > 0: C_1*e^(-t) + cos(πn/3)
