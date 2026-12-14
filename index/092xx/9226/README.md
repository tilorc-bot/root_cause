# 9226: Custom object multiplication by Sympy Matrix

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#9226](https://github.com/sympy/sympy/issues/9226) |
| **State** | open |
| **Labels** | `Uncategorised`, `core`, `matrices` |
| **Opened** | 2015-03-31 |
| **Updated** | 2019-03-22 |

## Body

I have an abstract class `CustomObject` (for example) that knows how to multiply itself by a sympy Matrix from the right (using `__rmul__`); but sympy, instead of discovering that it cannot multiply itself by a `CustomObject`, will instead treat it as a constant; leading to undesirable results.

For example (where `custom` is a `CustomObject` instance):

```
>>> sympy.Matrix([[1,2],[3,4]]) * custom
```

This leads to (since my `CustomObject` understands multiplication by sympy expressions):

```
[[1*custom, 2*custom],[3*custom, 4*custom]]
```

This works fine if `CustomObject` represents a scalar; but it my case, it does not. It represents a tensor.

Is there a way to cause sympy to instead call `__rmul__` (and `__radd__`), rather than assuming it knows what to do?

[FWIW: numpy provides this capability using `__array_priority__`, something which sympy uses also].

