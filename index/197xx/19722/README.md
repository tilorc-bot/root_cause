# 19722: assert infimum.is_comparable in Set._infimum_key not checked in non-debug execution

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#19722](https://github.com/sympy/sympy/issues/19722) |
| **State** | open |
| **Labels** | `solvers.solveset` |
| **Opened** | 2020-07-06 |
| **Updated** | 2020-07-11 |

## Body

Description:
I get an exception TypeError: cannot determine truth value of Relational when calling solveset(parse_expr("Eq(x**2/(a+x)-2,0)"),parse_expr("x")) in SymPy 1.6.1 using pybind11 embedded in C++, but no exception for that running Python interactively in a terminal. 

    #include <pybind11/embed.h>
    namespace py = pybind11;
    putenv((char*)"PYTHONOPTIMIZE=2");
    py::initialize_interpreter();
    py::module gSymPy   = py::module::import("sympy");
    py::object gParse   = gSymPy.attr("parse_expr");
    py::object solveset = gSymPy.attr("solveset");
    py::object result = solveset(parse_expr("Eq(x**2/(a+x)-2,0)"),parse_expr("x"))

TypeError: cannot determine truth value of Relational At:
/Python/lib/python3.8/sympy/core/relational.py(384): __nonzero__
/Python/lib/python3.8/sympy/core/compatibility.py(663): ordered

From interactive interpreter:
```
>>>solveset(parse_expr("Eq(x**2/(a+x)-2,0)"),parse_expr("x"))
Complement(FiniteSet(sqrt(2*a + 1) + 1, 1 - sqrt(2*a + 1)), FiniteSet(-a))
```

This eventually came down to _infimum_key(-a) returning -a in a non-debug build because expr.inf == -a and even though (-a).is_comparable is false, the assert was not being checked.

    def _infimum_key(expr):
        """
        Return infimum (if possible) else S.Infinity.
        """
        try:
            infimum = expr.inf
            assert infimum.is_comparable
            infimum = infimum.evalf()  # issue #18505
        except (NotImplementedError,
                AttributeError, AssertionError, ValueError):
            infimum = S.Infinity
        return infimum


