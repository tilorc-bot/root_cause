# 18377: Refactor the ODE tests to reduce repetition and make the examples usable for other things

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#18377](https://github.com/sympy/sympy/issues/18377) |
| **State** | open |
| **Labels** | `solvers.dsolve` |
| **Opened** | 2020-01-18 |
| **Updated** | 2020-12-28 |

## Body

Currently there are a lot of repetitive tests for ODEs in `test_ode.py`:
https://github.com/sympy/sympy/blob/f5413ff89530b14ffc9b7359717f8c7ad03d2c6c/sympy/solvers/tests/test_ode.py#L2839-L2847

We should make a function that does this so that those ODEs can be put neatly into data structures. For example given
```python
def test_odes_basic():
    eq = Eq(f(x).diff(x), 0)
    sol = Eq(f(x), C1)
    assert dsolve(eq, f(x)) == sol
    assert checkodesol(eq, sol)

    eq = Eq(f(x).diff(x), 1)
    sol = Eq(f(x), x + C1)
    assert dsolve(eq, f(x)) == sol
    assert checkodesol(eq, sol)
```
We could rewrite that as
```python
_odesol_basic = {
    'basic1': {
        'eq': Eq(f(x).diff(x), 0),
        'sol': Eq(f(x), C1),
    }
    'basic2': {
        'eq': Eq(f(x).diff(x), 1),
        'sol': Eq(f(x), x + C1),
    }
}

def test_ode_basic():
    _test_all_odesol(_odesol_basic)
```
The idea is that the `test_all` function can take care of ensuring that the equation and solution are fully tested in the normal way. For some cases there could be other parameters like `hint` or `func` (if the function is not `f(x)`). I guess some ODEs will have different solutions for different hints so they could be listed in some way. There will need to be some way to list XFAILs as well.

This can improve the tests:
1. We can make sure that all examples are fully tested properly
2. Some tests can be made faster e.g. it is probably not necessary to call `dsolve` twice with different hints.
3. Sometimes `dsolve` is tested with a particular hint but calling `dsolve` without the hint would invoke a different solver and we don't know that it would actually work.

Apart from making the test code more systematic the advantage of splitting out the different test examples into data structures is that we can use them for other things besides just running the normal test suite:
1. We can make a mega-test that tests every ODE against every possible hint. This would be too slow for the normal test suite but I am sure that many bugs would immediately be found.
2. We can use the examples for benchmarking to measure the performance of dsolve.
