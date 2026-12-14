# 24618: Some test files are slow to import

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#24618](https://github.com/sympy/sympy/issues/24618) |
| **State** | open |
| **Labels** | `Testing` |
| **Opened** | 2023-01-27 |
| **Updated** | 2023-03-13 |

## Body

Using this function, based on https://stackoverflow.com/questions/3365740/how-to-import-all-submodules

```py
import importlib
import pkgutil
import time

def import_submodules(module_path, module_name):
    """Import all submodules of a module, recursively."""
    res = {}
    for loader, module_name, is_pkg in pkgutil.walk_packages(
            module_path, module_name + '.'):
        t = time.perf_counter()
        try:
            # print(module_name)
            importlib.import_module(module_name)
        except ImportError:
            pass
        res[module_name] = time.perf_counter() - t
    return res
```

```py
>>> d = import_submodules(['./sympy'], 'sympy')
>>> for mod_name, t in sorted(list(d.items()), key=lambda i: i[1], reverse=True)[:10]:
...     print(f"{mod_name:<50} {t}")
sympy.ntheory.tests.test_qs                        10.240101424999999
sympy.solvers.ode.tests.test_single                3.836759819000001
sympy.external.tests.test_autowrap                 3.022349578
sympy.plotting.pygletplot.color_scheme             1.4653296479999938
sympy.printing.tests.test_jax                      0.6974053349999991
sympy.external.tests.test_codegen                  0.6109988249999994
sympy.simplify.hyperexpand_doc                     0.5969685459999994
sympy.integrals.meijerint_doc                      0.39718138599999975
sympy.abc                                          0.361709053000002
sympy.physics.control                              0.344704483000001
```

[`sympy.ntheory.tests.test_qs`](https://github.com/sympy/sympy/blob/master/sympy/ntheory/tests/test_qs.py), the worst offender, takes a long time to import because it has all of its asserts at the module level!

`test_single` is generating a lot of ODEs at import time because of the `@_add_example_keys` decorator. This should be refactored to not do any computation until the tests are run.

`test_autowrap` runs

```
f2pyworks = False
if f2py:
    try:
        autowrap(symbols('x'), 'f95', 'f2py')
    except (CodeWrapError, ImportError, OSError):
        f2pyworks = False
    else:
        f2pyworks = True
```

at the module level. We can refactor this into a function (which caches its result).

I haven't looked at the rest yet. Importing everything takes 24 seconds, so it can be worth it to clean up some of the long tail too. 
