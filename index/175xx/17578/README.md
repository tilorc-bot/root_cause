# 17578: Intermittent fails from test_invert_modular

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#17578](https://github.com/sympy/sympy/issues/17578) |
| **State** | open |
| **Labels** | `core.cache`, `solvers.solveset` |
| **Opened** | 2019-09-05 |
| **Updated** | 2019-09-07 |

## Body

When running the tests under pytest I get intermittent fails from `test_invert_modular` in `test_solveset.py`. The test always fails at this line: https://github.com/sympy/sympy/blob/38a17c48544a5482b05dfa5d9b452383e1df63d1/sympy/solvers/tests/test_solveset.py#L2072-L2073

I get this from running:
```console
$ pytest sympy/sets sympy/solvers/tests/test_solveset.py -n4
====================================================== test session starts =======================================================
platform darwin -- Python 3.5.7, pytest-4.3.1, py-1.8.0, pluggy-0.9.0
hypothesis profile 'default' -> database=DirectoryBasedExampleDatabase('/Users/enojb/current/sympy/sympy/.hypothesis/examples')
architecture: 64-bit
cache:        yes
ground types: python 

rootdir: /Users/enojb/current/sympy/sympy, inifile: pytest.ini
plugins: xdist-1.27.0, instafail-0.4.1, forked-1.0.2, doctestplus-0.3.0, cov-2.7.1, hypothesis-4.32.3
gw0 [291] / gw1 [291] / gw2 [291] / gw3 [291]
...................................................x...................................................................... [ 41%]
.x.............................x.........s....................x.........x.......x..............x.......s.x..x..........x.x [ 83%]
x...........................x.x.x.....F...x.x..                                                                            [100%]
============================================================ FAILURES ============================================================
______________________________________________________ test_invert_modular _______________________________________________________
[gw2] darwin -- Python 3.5.7 /Users/enojb/current/sympy/35venv/bin/python3.5

    def test_invert_modular():
        x, y = symbols('x y')
        n = Dummy('n', integer=True)
        from sympy.solvers.solveset import _invert_modular as invert_modular
    
        # non invertible cases
        assert invert_modular(Mod(sin(x), 7), S(5), n, x) == (Mod(sin(x), 7), 5)
        assert invert_modular(Mod(exp(x), 7), S(5), n, x) == (Mod(exp(x), 7), 5)
        assert invert_modular(Mod(log(x), 7), S(5), n, x) == (Mod(log(x), 7), 5)
        # a is symbol
>       assert invert_modular(Mod(x, 7), S(5), n, x) == \
                (x, ImageSet(Lambda(n, 7*n + 5), S.Integers))
E       assert (Mod(x, 7), 5) == (x, ImageSet(Lambda(_n, 7*_n + 5), Integers))
E         At index 0 diff: Mod(x, 7) != x
E         Use -v to get the full diff

sympy/solvers/tests/test_solveset.py:2074: AssertionError
                                                         DO *NOT* COMMIT!                                                         
================================== 1 failed, 271 passed, 2 skipped, 17 xfailed in 99.19 seconds ==================================
```
In the above I'm using `-n4` to run tests with 4 cores using `pytest-xdist`. Running like that I see the error maybe 50% of the time. Without `-n4` I don't seem to see this error.

However if I run the test directly I don't see this failure ( I just tried 20 times in a row):
```console
$ pytest sympy/sets sympy/solvers/tests/test_solveset.py -k test_invert_modular
====================================================== test session starts =======================================================
platform darwin -- Python 3.5.7, pytest-4.3.1, py-1.8.0, pluggy-0.9.0
hypothesis profile 'default' -> database=DirectoryBasedExampleDatabase('/Users/enojb/current/sympy/sympy/.hypothesis/examples')
architecture: 64-bit
cache:        yes
ground types: python 

rootdir: /Users/enojb/current/sympy/sympy, inifile: pytest.ini
plugins: xdist-1.27.0, instafail-0.4.1, forked-1.0.2, doctestplus-0.3.0, cov-2.7.1, hypothesis-4.32.3
collected 291 items / 290 deselected / 1 selected                                                                                

sympy/solvers/tests/test_solveset.py .                                                                                     [100%]

============================================ 1 passed, 290 deselected in 0.99 seconds ============================================
```

My guess is that this something to do with cacheing or non-deterministic iteration order. Right now I've been testing this with Python 3.7 on OSX but I *think* I've also seen it on other Python versions and on Linux (not sure about that though).

CC @jmig5776 
