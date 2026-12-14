# 11414: Strange performance issues with Log

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#11414](https://github.com/sympy/sympy/issues/11414) |
| **State** | open |
| **Labels** | `Performance`, `external` |
| **Opened** | 2016-07-20 |
| **Updated** | 2019-03-14 |

## Body

I've be running into some strange performance issues with `sympy.log`.  I've tried to reproduce a minimal example but am unable to.
### How to reproduce

It should be possible to reproduce this issue in Mathics:
- checkout revision fd83891ab39cc1fb1b77f20632ab2fd36d1f1551 from https://github.com/mathics/Mathics
- `python setup.py develop`
- `python mathics.main.py -e 'x = Times@@Range[5000]; IntegerLength[x] // AbsoluteTiming'` (slowdown seems to occur about 5% of the time so repeat this a few times until it occurs).

The `IntegerLength` command usually takes 0.1s but when this bug is hit it takes over 200s on my machine.
### Analysis

I've captured a profile of the issue ([attached prof.txt](https://github.com/sympy/sympy/files/373999/prof.txt)).

Digging into things, the slowdown is due to `<pow>` calls in `_test` in `primetest.py` (called from `round@expr.py`, which calls `_ask@assumptions.py`).
### Minimal example (does not trigger)

The offending command (in `mathics/builtin/integer.py`  line `141`) is:

``` python
result = sympy.Integer(sympy.log(abs(n), b)) + 1
```

when `n` is a `long` with value equal tothe product of `1 .. 5000`, and `b = 10` is an `int`.

Running this command in the shell with the same inputs does **not** trigger this bug:

```
%timeit sympy.Integer(sympy.log(result, 10)) + 1
The slowest run took 8.52 times longer than the fastest. This could mean that an intermediate result is being cached.
1000 loops, best of 3: 1.13 ms per loop
```
### Version info:

CPython 2.7.12 (default, Jun 28 2016, 08:31:05)  using SymPy 1.0, mpmath 0.19

