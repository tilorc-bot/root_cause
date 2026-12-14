# 28553: Errors when sampling from RVs that allow non-integer values

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#28553](https://github.com/sympy/sympy/issues/28553) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2025-11-05 |
| **Updated** | 2025-11-05 |

## Body

While exploring the stats API, I've come across some errors:

```python
import sympy.stats as st

# these work
st.sample(st.Die('D'))
st.sample(st.Normal('N', 0, 1))
st.sample(st.Bernoulli('B', .5))

# these do not work
st.sample(st.Coin('C'))  # TypeError: Cannot convert symbols to int
st.sample(st.Bernoulli('B', .5, 'Y', 'N'))  # SympifyError: SympifyError: "cannot sympify object of type <class 'function'>"
st.sample(st.DiscreteUniform('U', sp.symbols('a b')))  # TypeError: Cannot convert symbols to int
```
