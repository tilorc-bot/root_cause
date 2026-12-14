# 14809: secondquant.py evaluate_deltas eliminates non-dummy indices

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#14809](https://github.com/sympy/sympy/issues/14809) |
| **State** | open |
| **Labels** | `physics`, `tensor` |
| **Opened** | 2018-06-19 |
| **Updated** | 2019-02-09 |

## Body

My use of secondquant.py requires that I sum over some indices but not others. My understanding is that SymPy assumes an index is summed over if it is a dummy, and not summed over otherwise. (See the _expand_operators docstring, and that we have substitute_dummies instead of substitute_symbols.) When I use the evaluate_deltas function, it can eliminate an index that is not marked as a dummy. It can eliminate an index that I'm not summing over!

Example:
```python
from sympy.physics.secondquant import F, evaluate_deltas, KroneckerDelta
from sympy import symbols, Dummy

t = symbols('t')
a = symbols('a', cls=Dummy, above_Fermi=True)
term = KroneckerDelta(a, t)*F(t)

display(term)
# The below line gives F(a), but the expression can't be simplified.
# If t is below fermi, for instance, I expect 0.
display(evaluate_deltas(term))
```

First, is this a case of SymPy giving me the wrong result, or do I misunderstand the second quantization module? If the latter, I think that clarifying the documentation would be very much in order, and I'd also appreciate help on how to tell SymPy that even though an index appears twice, I really don't want to sum over it.

If it is a bug, I can take a shot at fixing this. It should just be a case of adding `is_Dummy` checks to the delta evaluation and modifying the test case.
