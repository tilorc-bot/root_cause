# 6670: Merge test_pickle with test_args

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#6670](https://github.com/sympy/sympy/issues/6670) |
| **State** | open |
| **Labels** | `Enhancement`, `Testing`, `imported` |
| **Opened** | 2012-12-20 |
| **Updated** | 2021-11-19 |

## Body

We currently rigorously test that Basic classes are rebuildable from .args in the test_args.py file, which tests every Basic object, and even includes a test to make sure that every object is included, so that when new objects are written, new tests are added.  We should do the same for test_pickle, which tests that SymPy objects work with pickle, copy, and deepcopy.  Basically, our picklablity is low, and this would be a good step in getting it fixed, since it would show exactly what works and what doesn't.  We could use the exact same object tests from test_args.  For each object, it would just need to test `obj.__class__(*obj.args) == obj` and `pickle.loads(pickle.dumps(obj)) == obj` (and so on).

Original issue for #6670: http://code.google.com/p/sympy/issues/detail?id=3571
Original author: https://code.google.com/u/asmeurer@gmail.com/

