# 8084: Lambdify: modules kwarg to override, not completely define namespace

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#8084](https://github.com/sympy/sympy/issues/8084) |
| **State** | open |
| **Labels** | `Needs Decision`, `utilities.lambdify` |
| **Opened** | 2014-09-23 |
| **Updated** | 2019-03-24 |

## Body

In the current implementation of `lambdify`, if a user passes in `modules`, they completely define the namespace. I feel this is unexpected behavior. 

For example, suppose I wanted to use `numpy.array` instead of `numpy.matrix` for defining matrices. Passing in `modules={'ImmutableMatrix': numpy.array}` means no other functions are defined in the namespace. Instead I'd have to write: `modules=[{'ImmutableMatrix': numpy.array}, 'numpy']`. If we add `scipy` support in the future, this would also have to be defined.

**Proposal:**

Let `lambdify` have defaults that it will fall back on. These are (in order of priority) 'math', 'numpy' (if available), 'mpmath', and 'sympy'. User defined moduels are prepended to this list (if provided). The namespace is then filled in reverse order, so things defined earlier in the list will override things defined later. This allows users to specify simple dicts of functions without having to fully define everything. They can still choose to use `mpmath` or `sympy` instead, these will be prepended and will update the dict of any keys they define.

**Potential Issues:**

This _is_ an api break, but I don't think it's that big of a deal. The only difference in behavior would be that if a user _doesn't_ specify a function it won't error, but will instead fall back on the defaults. I feel this is fine because:
- I can't think of a use case where erroring is better
- It won't error upon creation, but instead upon use. This delay in the error makes using it as a signaling mechanism in a try block difficult (and I can't see anyone doing that).

I'd like to get a decision on this quickly, as my current fix for the deprecation issues in lambdify is using this proposal. I can revert fairly easily, but I'd prefer this functionality over the current one in master.

