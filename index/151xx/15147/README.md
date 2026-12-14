# 15147: warning in Theano code tests

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#15147](https://github.com/sympy/sympy/issues/15147) |
| **State** | open |
| **Labels** | `Testing`, `printing` |
| **Opened** | 2018-08-25 |
| **Updated** | 2019-03-05 |

## Body

`sympy/printing/tests/test_theanocode.py` raises the following warning:
"""
/home/travis/miniconda/envs/test-environment/lib/python2.7/site-packages/theano/gof/opt.py:251: UserWarning: WARNING: Supervisor is not added. Please build a FunctionGraphvia theano.compile.function_module.std_graph()or add the Supervisor class manually.
  sub_prof = optimizer.optimize(fgraph)
"""
Should anything be done about this?
