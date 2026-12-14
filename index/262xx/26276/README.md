# 26276: How to handle assumptions in physics.vector and physics.mechanics?

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#26276](https://github.com/sympy/sympy/issues/26276) |
| **State** | open |
| **Labels** | `physics.mechanics`, `physics.vector` |
| **Opened** | 2024-02-26 |
| **Updated** | 2024-02-28 |

## Body

There is a series of related open/closed issues and pull requests on the topic of the usage of assumptions in the `sympy.physics.vector` and `sympy.physics.mechanics` modules. Here is the list I found:
- #9704 PR proposing to give dynamicsymbols and the utilized time symbol the `real=True` assumption
- #9818 A more complete attempt building upon #9704 which ran into several issues
- #12941 Adds a `TIME` constant to `sympy.physics.vector.functions` building upon #9818
- #17714 PR proposing to add a time constant to `sympy.physics.vector.functions` and use monkey patching
- #21027 PR proposing to make `dynamicsymbols._t` public, i.e. `dynamicsymbols.t`

Based on the above PRs/issues I would summarize them as follows:
- We should use the `real=True` assumption for the time symbol
- We should use the `real=True` assumption for the created `dynamicsymbols`
- We should have a more public method to get and set the time symbol
- We must maintain backward compatibility:
```python
import sympy as sm
import sympy.physics.mechanics as me

# Check 1
# me.dynamicsymbols._t is utilized in a lot of wild code, so it should exist.
me.dynamicsymbols._t

# Check 2
# Users may have been creating their own symbol for differentiation.
f = me.dynamicsymbols("f")
assert f.diff(sm.Symbol("t")) == f.diff(me.dynamicsymbols._t)

# Check 3
# Users may have been specifying their own time symbol to be used in me.dynamicsymbols
# Though this could be deprecated: https://github.com/sympy/sympy/pull/9818#issuecomment-789541244
tau = sm.Symbol("tau")
me.dynamicymbols._t = tau
f = me.dynamicsymbols("f")
assert f.args == (tau,)
```
Please, let me know if I forget any backward compatibility checks.

An advantage of using the `real=True` assumption is that it simplifies results like the differentiation of `Abs`:
```python
import sympy as sm
t = sm.Symbol("t")
f = sm.Function("f")(t)
print(sm.Abs(f).diff(t))
# (re(f(t))*Derivative(re(f(t)), t) + im(f(t))*Derivative(im(f(t)), t))*sign(f(t))/f(t)
t_re = sm.Symbol("t", real=True)
f_re = sm.Function("f", real=True)(t_re)
print(sm.Abs(f_re).diff(t_re))
# sign(f(t))*Derivative(f(t), t)
```

In the previous PRs, there seem to be a few different solutions:
- Using a `time` kwarg similary to `var` in `physics.control`. However, it seems to be disliked as it requires a lot of changes.
- Using `dynamicsymbols.t`. However, using a general time symbol not tied as a function attribute seems to be preferred. Additionally, backward compatibility with check 1 is a bit messy.
- Using constant `sympy.physics.vector.functions.TIME`. However, this does not go well with backward compatibility for check 1. Additionally, one would have to use monkey-patching to change the symbol.
- Additionally, several of the solutions change the default behavior to use `Symbol("t", real=True)`. However, this will also break check 2.

I would propose to introduce a `CONFIG` constant in `sympy.physics.vector`. Another name could be `DynamicsContext` or something, but I like `CONFIG` as it is short and quite clear.
`CONFIG` would be an instance of `_Config`, of which we just create one. I would have the following feature requests for this object:
- `CONFIG` must not specify any assumptions on initialization to maintain backward compatibility.
- `CONFIG` should provide a time symbol, e.g. a property `t`, which can just refer to `dynamicsymbols._t` for backward compatibility reasons.
- `CONFIG` should provide an option to store assumptions to be used by `dynamicsymbols`.
- `CONFIG` should provide an easy method to method to turn on the `real` assumption for both the time symbol as well as the `dynamicsymbols`

As for creating normal symbols, I would propose that one could use something like the following:
```python
import sympy as sm
import sympy.physics.mechanics as me

sm.symbols("sym", **me.CONFIG.assumptions)
```

