# 10007: `srepr' ignores the `evaluate' flag

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#10007](https://github.com/sympy/sympy/issues/10007) |
| **State** | open |
| **Labels** | `core`, `utilities` |
| **Opened** | 2015-10-20 |
| **Updated** | 2019-03-20 |

## Body

The following behavior violates the requirement specified in the [documentation](http://docs.sympy.org/latest/modules/printing.html?highlight=srepr#module-sympy.printing.repr):

``` python
>>> e = Add(x, -x, evaluate=False)
>>> eval(srepr(e)) == e  # the output should be `True'
False
>>> e
-x + x
>>> srepr(e)  # note the absence of the `evaluate=False' flag
Add(Mul(Integer(-1), Symbol('x')), Symbol('x'))
>>> eval(srepr(e))
0
```

I noticed this behavior when trying to establish pickling/unpickling mechanism for my application.  It needs to save the exact form of an expression (i.e., without evaluation) to the disk and be able to retrieve it back to the memory.  Before trying with sympy's `srepr`, I have tried python's built-in `pickle`, `cloudpickle`, and `dill`.  All these libraries failed to unpickle the expression without evaluation.

I have verified that the dumped string is in the unevaluated form:

``` python
>>> from pickle import dumps, loads
>>> dumps(e) == dumps(e.simplify())
False
```

But the unpickled expression will be automatically evaluated:

``` python
>>> loads(dumps(e))
0
>>> e
-x + x
```

That is as far as I have investigated so far.  If `srepr` is not used in the unpickling process, then they might be separate issues.  For the unpickling issue, maybe the initialization arguments should be passed at pickling time, so that the unpickler knows how to unpickle, as described in the [python documentation](https://docs.python.org/2/library/pickle.html#pickling-and-unpickling-normal-class-instances).  Nonetheless, they both exhibit similar behavior and seem to affect quite a number of serialization/deserialization operations.

