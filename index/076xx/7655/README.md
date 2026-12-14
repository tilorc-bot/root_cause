# 7655: Drop imageset method for ImageSets

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#7655](https://github.com/sympy/sympy/issues/7655) |
| **State** | open |
| **Labels** | `sets` |
| **Opened** | 2014-06-27 |
| **Updated** | 2019-11-04 |

## Body

The current method to initialize ImageSet is using the `imageset` method. Quoting @mrocklin from https://github.com/sympy/sympy/pull/7523#discussion_r13864214

> convention(current) is to put simplification logic inside the lower-cased function imageset and keep ImageSet rather logic free.

This is different from other classes of sets such as `Union` and `Intersection` which have the simplification rule under `.reduce` method. There `evaluate=False` is used to produce an unevaluated class object. Therefore we should probably drop `imageset` method.

