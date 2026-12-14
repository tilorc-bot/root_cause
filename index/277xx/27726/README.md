# 27726: Should not finite imply infinite? Should `ask(Q.finite(x) | Q.infinite(x))` give True?

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#27726](https://github.com/sympy/sympy/issues/27726) |
| **State** | open |
| **Labels** | `assumptions` |
| **Opened** | 2025-03-09 |
| **Updated** | 2025-04-03 |

## Body

Currently:
```python
print(ask(Q.infinite(x), ~Q.finite(x))) # gives None

x = symbols("x", finite=False)
x.is_infinite # gives True
```

From [the assumptions guide](https://docs.sympy.org/latest/guides/assumptions.html):

> A vanilla symbol is defined by not knowing whether it is finite etc but there is no clear definition of what it should actually represent. It is tempting to think of it as an “arbitrary complex number or possibly one of the infinities” but there is no way to query an arbitrary (non-symbol) expression in order to determine if it meets those criteria. It is important to bear in mind that within the SymPy codebase and potentially in downstream libraries many other kinds of mathematical objects can be found that might also have commutative=True while being something very different from an ordinary number (in this context even SymPy’s standard infinities are considered “ordinary”).

If an expression is undefined, it is neither finite nor infinite. But it seems like symbols are assumed to not be undefined by default. So I think `~Q.finite` should imply `Q.infinite` as this allows us to make more inferences. However, I wonder if there's some mathematical object that is considered neither finite nor infinite. If someone were to define such an object, the rule not finite implies infinite would be wrong.

Currently, checking if a matrix is finite with the old assumptions raises an exception. 
