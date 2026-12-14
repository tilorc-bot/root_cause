# 18445: Matrix refactor - moving matrix methods to functions

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#18445](https://github.com/sympy/sympy/issues/18445) |
| **State** | open |
| **Labels** | `matrices` |
| **Opened** | 2020-01-24 |
| **Updated** | 2020-03-10 |

## Body

Quoting @siefkenj:

I haven't been keeping up with recent changes, but I have some comments from when I was doing the major refactors.

  1) Indeed there is too much packed into the `Matrix` class (autocomplete goes wild on a matrix object...), and it is quite tangled. I tried my best to untangle it at the time. I am not sure what can be done without breaking compatibility. (I know there was a PR of my that was reverted which tried to deprecate strangely named functions like `LUdocompsition_Simple` etc.
  2) The original intent of the `_eval_*` functions was to have a consistently named place where the logic of the actual computations took place. Basic argument checking would be done before passing to an `_eval_*` function, so none of them would have to do that. Of course `SparseMatrix`, etc., could override those functions, but even if they were never overridden, they would still exist with a consistent name for someone hunting through the code. 
  3) The first few matrix classes should work in a mix-in type way. It's only the "later" classes that need to draw on a variety of matrix methods and require multiple inheritance. 

@oscarbenjamin Can you give an example of what you mean by organizing Matrices with mixins and composition?

I'm not sold on the idea of moving the `_eval_*` methods out of the matrix class and replacing them with regular `_*` functions. I think `mat._det(...)` is easier to read than `_det(mat, ...)`. I also don't see how this removes any complexity down the line, but I think it does make the code more unpredictable to the reader. For which functions should there be a corresponding `_*` method that is called where the computations are done? How are these functions grouped (in files)? Are these functions supposed to only use "basic" matrix methods even if that means writing a longer/more confusing algorithm? Or, are you going to import a tangled web of these functions from various files?

_Originally posted by @siefkenj in https://github.com/sympy/sympy/pull/18441#issuecomment-578002403_
