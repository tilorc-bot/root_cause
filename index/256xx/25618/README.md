# 25618: Deprecating `evaluate(False)`

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#25618](https://github.com/sympy/sympy/issues/25618) |
| **State** | open |
| **Labels** | `unevaluated` |
| **Opened** | 2023-09-01 |
| **Updated** | 2025-11-23 |

## Body

The `evaluate(False)` context manager beaks everything. Users are constantly using it and then finding that it does not do what they wanted it to do. I think that it should either be deprecated or at least documentation should be very clear about the extremely limited circumstances in which it could reasonably be used.

Some recent issues and discussion: gh-25616 gh-25558 https://github.com/sympy/sympy/pull/25515#issuecomment-1678944787 gh-16776 https://github.com/sympy/sympy/pull/24549#issuecomment-1397452683 https://github.com/sympy/sympy/issues/24077#issuecomment-1254824503 gh-20715

It is clear that a lot of users want to be able to work with unevaluated expressions and SymPy should be improved to support that somehow. However `evaluate(False)` is a terrible way of doing it that cannot ever be made to work properly. Far too much of SymPy's internals depend on automatic evaluation for anything nontrivial to work under the conditions of `evaluate(False)`.

Note that I mean `evaluate(False)` here as distinct from `evaluate=False` e.g.:
```python
In [3]: with evaluate(False):
   ...:     e1 = x + x
   ...: 

In [4]: e2 = Add(x, x, evaluate=False)

In [5]: e1
Out[5]: x + x

In [6]: e2
Out[6]: x + x
```
There are problems with passing `evaluate=False` as in the case of `e2` but in principle it is something that could be made to work (I know others disagree). Using `with evaluate(False)` is okay in this particular case where all that is done is to create a single expression inside the `with` block but will break any nontrivial call to almost any SymPy function: that is what should be discouraged.

It is confusing to users that `evaluate(False)` will break any function like `solve`, `integrate`, `simplify` etc because they do not realise that SymPy has no mechanism for disabling its effect in internal code and all of SymPy's internals depend on `evaluate(True)`. It is impossible to write code for things like `solve` etc in such a way that they could work under the effect of `evaluate(False)`. I don't think that it is possible to communicate clearly to most users what are the SymPy operations that could reasonably be expected to succeed under `evaluate(False)`.

It is also impossible to make it so that `evaluate(False)` actually works in the cases where its use might be reasonable because there is no general mechanism that makes it work: the code to check the global variable needs to be added to *every* Basic subclass and there will always be cases where it is not checked.

I think that firstly we should not suggest that the use of `evaluate(False)` is ever a good idea. The docs should simply discourage its use altogether. We should also not try to fix anything so that `evaluate(False)` can be made to work slightly better in any particular case because it will never work properly and will just be a never ending source of disappointment to users.

Secondly I think that if we are going to support unevaluated expressions in any way at all then it should be by passing `evaluate=False` explicitly. The conclusion at https://github.com/sympy/sympy/pull/25515#issuecomment-1678667420 that `evaluate=False` does not need to be provided by `parse_latex_lark` because users can use `evaluate(False)` is entirely backwards. That PR by the way is going to mean that many users will not want to use the Lark-based LaTeX parser because they *really* do want to have parsing without evaluation (CC @wermos @sylee957). I don't know if that change affects `parse_latex` but it will definitely be viewed as a regression by many SymPy users if `parse_latex` no longer supports parsing without evaluation at the time of the SymPy 1.13 release.

I do think that there should be some better way to support unevaluated expressions. It is absolutely something that users want and also absolutely something that SymPy does not handle well. Some SymPy contributors talk about unevaluated expressions as being "broken" or make other disparaging comments about the idea of using them at all. I think it is important to acknowledge that wanting to use unevaluated expression is a very valid usecase. For example SymPy has loads of code for parsing and printing expressions in different formats: those would be very useful for all sorts of things if you could control it so that the parsing and printing did not mess up the expressions by evaluating/altering everything in between.

However while unevaluated expression are an important use case the specific mechanism of `evaluate(False)` is a terrible idea that can never work properly. It cannot be fixed properly so we should not try to fix it and should focus instead on discouraging its use and on creating better alternatives for what users actually want to do.
