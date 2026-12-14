# 22321: Improve array expressions module

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#22321](https://github.com/sympy/sympy/issues/22321) |
| **State** | open |
| **Labels** | `tensor` |
| **Opened** | 2021-10-19 |
| **Updated** | 2021-11-02 |

## Body

_This issue is an overview of the points mentioned in #22265. Other ideas are welcome and will be collected in the to-do list here._

### To-do
- [x] `ArraySlice` should have a `shape` argument, not variadic arguments
  https://github.com/sympy/sympy/pull/22265#issuecomment-946069971
  --> #22324
- [ ] Accept single index and negative indices in `ArrayElement`
  --> #22396 
- [ ] Accept ellipsis (`...`) as argument to `ArraySymbol.__getitem__()`
  https://github.com/sympy/sympy/pull/22396#issuecomment-957328349
- [ ] https://github.com/sympy/sympy/pull/22265
- [ ] #21961 
- [ ] #21962 
- [ ] #22279 

### Icebox
- [ ] Reduce logics in `__new__` methods
  https://github.com/sympy/sympy/pull/22265#issuecomment-945861094
- [ ] Merge `sympy.tensor.array.expressions.array_expressions` into main module `sympy.tensor.array.expressions`
