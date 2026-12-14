# 15034: sympy_benchmark tests failing with SymPy 1.2

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#15034](https://github.com/sympy/sympy/issues/15034) |
| **State** | open |
| **Labels** | `Testing` |
| **Opened** | 2018-08-05 |
| **Updated** | 2019-04-21 |

## Body

A couple of tests are failing, seemingly due to some functions returning different outputs. If you run `py.test` in the `sympy_benchmarks` repo, you get:

```
moorepants@garuda:sympy_benchmarks(master)$ py.test
========================================== test session starts ==========================================
platform linux -- Python 3.5.5, pytest-3.7.0, py-1.5.4, pluggy-0.7.1
rootdir: /home/moorepants/src/sympy_benchmarks, inifile:
plugins: xonsh-0.7.2
collected 4 items                                                                                       

benchmarks/tests/test_dsolve.py F                                                                 [ 25%]
benchmarks/tests/test_integrate.py F                                                              [ 50%]
benchmarks/tests/test_solve.py .                                                                  [ 75%]
slow_benchmarks/tests/test_refine.py .                                                            [100%]

=============================================== FAILURES ================================================
___________________________________________ test_make_ode_01 ____________________________________________

    def test_make_ode_01():
        ode, params = _make_ode_01()
        t, y, y0, k = params
        result = dsolve(ode, y[1](t))
        eq_assumption = sympy.Q.is_true(Eq(k[1], k[0]))
        refined = result.refine(~eq_assumption)
        ignore = k + y0 + (t,)
        int_const = [fs for fs in refined.free_symbols if fs not in ignore][0]
        ref = int_const*exp(-k[1]*t) - exp(-k[0]*t)*k[0]*y0[0]/(k[0] - k[1])
>       assert (refined.rhs - ref).simplify() == 0
E       assert Piecewise((0, Ne(k0, k1)), (k0*u0*(t*(k0 - k1)*exp(k0*t) + exp(k1*t))*exp(-t*(k0 + k1))/(k0 - k1), True)) == 0
E        +  where Piecewise((0, Ne(k0, k1)), (k0*u0*(t*(k0 - k1)*exp(k0*t) + exp(k1*t))*exp(-t*(k0 + k1))/(k0 - k1), True)) = <bound method Expr.simplify of -C1*exp(-k1*t) + k0*u0*exp(-k0*t)/(k0 - k1) + (C1 + k0*u0*Piecewise((-exp(k1*t)/(k0*exp(k0*t) - k1*exp(k0*t)), Ne(k0, k1)), (t, True)))*exp(-k1*t)>()
E        +    where <bound method Expr.simplify of -C1*exp(-k1*t) + k0*u0*exp(-k0*t)/(k0 - k1) + (C1 + k0*u0*Piecewise((-exp(k1*t)/(k0*exp(k0*t) - k1*exp(k0*t)), Ne(k0, k1)), (t, True)))*exp(-k1*t)> = ((C1 + k0*u0*Piecewise((-exp(k1*t)/(k0*exp(k0*t) - k1*exp(k0*t)), Ne(k0, k1)), (t, True)))*exp(-k1*t) - C1*exp(-k1*t) - k0*u0*exp(-k0*t)/(k0 - k1)).simplify
E        +      where (C1 + k0*u0*Piecewise((-exp(k1*t)/(k0*exp(k0*t) - k1*exp(k0*t)), Ne(k0, k1)), (t, True)))*exp(-k1*t) = Eq(v(t), (C1 + k0*u0*Piecewise((-exp(k1*t)/(k0*exp(k0*t) - k1*exp(k0*t)), Ne(k0, k1)), (t, True)))*exp(-k1*t)).rhs

benchmarks/tests/test_dsolve.py:17: AssertionError
_________________________________________ test_make_integral_01 _________________________________________

    def test_make_integral_01():
        integral, params = _make_integral_01()
        intgr = integral.doit()
        u0, k, l, t = params
    
        # eq: k == l, neq: k != l
        ref_eq = k*u0*t
        ref_neq = -k*u0/(k-l)*(exp(t*(l-k)) - 1)
    
        refined_eq = integral.subs({l: k}).doit()
        assert (refined_eq - ref_eq).simplify() == 0
    
        eq_assumption = sympy.Q.is_true(sympy.Eq(l, k))
        refined_neq = sympy.refine(intgr, ~eq_assumption).simplify()
        print(refined_neq)
        print(ref_neq)
>       assert (refined_neq - ref_neq).simplify() == 0
E       assert Piecewise((0, Ne(k, l)), (k*u0*(t*(k - l)*exp(t*(k - l)) - exp(t*(k - l)) + 1)*exp(-t*(k - l))/(k - l), True)) == 0
E        +  where Piecewise((0, Ne(k, l)), (k*u0*(t*(k - l)*exp(t*(k - l)) - exp(t*(k - l)) + 1)*exp(-t*(k - l))/(k - l), True)) = <bound method Expr.simplify of k*u0*(exp(t*(-k + l)) - 1)/(k - l) + Piecewise((k*u0*(-exp(t*(-k + l)) + 1)/(k - l), Ne(k, l)), (k*t*u0, True))>()
E        +    where <bound method Expr.simplify of k*u0*(exp(t*(-k + l)) - 1)/(k - l) + Piecewise((k*u0*(-exp(t*(-k + l)) + 1)/(k - l), Ne(k, l)), (k*t*u0, True))> = (Piecewise((k*u0*(-exp(t*(-k + l)) + 1)/(k - l), Ne(k, l)), (k*t*u0, True)) - -k*u0*(exp(t*(-k + l)) - 1)/(k - l)).simplify

benchmarks/tests/test_integrate.py:24: AssertionError
----------------------------------------- Captured stdout call ------------------------------------------
Piecewise((k*u0*(-exp(t*(-k + l)) + 1)/(k - l), Ne(k, l)), (k*t*u0, True))
-k*u0*(exp(t*(-k + l)) - 1)/(k - l)
=========================================== warnings summary ============================================
benchmarks/tests/test_solve.py::TestPoly
  cannot collect test class 'TestPoly' because it has a __init__ constructor

-- Docs: http://doc.pytest.org/en/latest/warnings.html
============================ 2 failed, 2 passed, 1 warnings in 16.40 seconds ============================
```
