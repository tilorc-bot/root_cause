# 23037: Clarify what is public and what is private

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#23037](https://github.com/sympy/sympy/issues/23037) |
| **State** | open |
| **Labels** | `Uncategorised` |
| **Opened** | 2022-02-07 |
| **Updated** | 2023-02-25 |

## Body

Right now there is not a clear distinction between what is public and what is private in SymPy's API surface. This has led to a "worst of both worlds" state where we default assume everything is public. For example, consider some of the active deprecations (see https://github.com/sympy/sympy/pull/22900, and once that is merged, https://docs.sympy.org/dev/explanation/active-deprecations.html). Quite a few deprecations are for things that clearly should not have been considered public anyway, i.e., we should have been free to make the change without having to worry about a backwards compatibility break. Some examples of this were removing the `_mat` and `_smat` attributes from `Matrix` and `SparseMatrix`, and several deprecations involving moving things to different files (like moving some traversal functions from `sympy.utilities` to `sympy.core`). 

On the other hand, there is the opposite where someone may create a helper function and have had it in their head that it was supposed to be internal only, but then later refactor it only to find that  users found it and were using it.

I expect this issue will be quite challenging to completely figure out. Here are some reasons why this won't be easy

- The only thing that we can say for now is that anything in the top-level namespace (in `sympy/__init__.py`) definitely *is* public. However, this only works one way. There are a lot of things that aren't in the top-level namespace but should still be public. Some things are just not included but probably should be (e.g., any exception that a public SymPy function can raise really ought to be exported). But in other instances entire submodules are explicitly separate from the top-level, like `sympy.stats`, `sympy.codegen`, and so on. There are also a lot of classes that aren't exported but are designed to be subclassed and are therefore public, like the printers. 
- Currently our documentation lists both public and private functions (see https://github.com/sympy/sympy/issues/22105). This means that we can't really say that something is public if it is included in the docs site, because we intentionally document internal functions. We do want to fully split this out so that the main reference part of the docs is only public functions, but this is somewhat of a chicken/egg problem. We can't split out the docs until we know what is public and what is not. 
- A lot of the SymPy API is in methods. Methods are harder because they aren't split by namespace like functions are. Also a lot of methods intentionally start with an underscore, like `_eval_...` methods. Are these considered public or private? This also means that we can't just solve this by saying something is public iff it is in an `__init__.py` (not that I think that's necessarily the best solution anyway).
- It's completely unclear in what instances submodule names are considered part of the public API. If someone does `from sympy.core.function import Function` and we later decide to move `Function` to a different file, or rename `function.py`, is that an API break? If it were something like `sympy.printing.str.StrPrinter`, it would be clear cut, because `StrPrinter` is public API (it's designed to be subclassed), but isn't in the top-level namespace. But for `Function` it is in the top-level namespace. So can we say that people should never be importing it from the specific submodule? I think we should, but I don't know if we've ever made that explicit to users.
- In what cases is the subclass structure of public classes part of the API? We want people to be able to subclass SymPy classes to create their own objects. But, for instance, is the current layout of the matrix subclasses all part of the public API? What about certain superclasses in functions like `TrigonometricFunction`?

Ideally we would have some global way for users to tell what is public and what isn't. Anything that is public would not change in a breaking way. We should then be free to change anything that isn't without deprecation.

Here are some heuristics I wrote at https://github.com/sympy/sympy/pull/22900 (will be at https://docs.sympy.org/dev/guides/contributing/deprecations.html#when-does-a-change-require-deprecation)

**Public API**

- Function names.
- Keyword argument names.
- Keyword argument default values.
- Submodule names.
- The mathematical conventions used to define a function.

**Private API**
- The precise form of an expression. In general, functions may be changed to return a different but mathematically equivalent form of the same expression. This includes a function returning a value which it was not able to compute previously.
- Positional argument names.
- Functions and methods that are private, i.e., for internal use only. Such things should generally be prefixed with an underscore `_`, although this convention is not currently universally adhered to in the SymPy codebase.
- Anything explicitly marked as "experimental".
- Changes to behavior that were mathematically incorrect previously (in general, bug fixes are not considered breaking changes, because despite the saying, bugs in SymPy are not features).
- Anything that was added before the most recent release. Code that has not yet made it into a release does not need to be deprecated. If you are going to change the API of new code, it is best to do it before a release is made so that no deprecations are necessary for future releases.

But even these already have some exceptions, and we haven't really formally agreed upon any of them.

The most obvious answer here is to use the underscore convention, but it isn't clear to me that that will 100% work in all cases. It also somewhat keeps things in the "public by default" state where unless someone remembers to add an underscore to a helper function, it won't be private. I think I might instead prefer some way to explicitly mark things as public, and anything that isn't explicitly marked isn't public. Of course, users could request something that isn't marked to be made public, and we could then take a closer look at it to see if it makes sense. 

And I think it should go without saying, but whatever we decide here should be made with a deprecation so that people that are using things that are currently ambiguous can have a chance to stop using them if they are changed to be explicitly private.
