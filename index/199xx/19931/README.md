# 19931: Some WienerProcess bugs and possible features

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#19931](https://github.com/sympy/sympy/issues/19931) |
| **State** | open |
| **Labels** | `stats` |
| **Opened** | 2020-08-09 |
| **Updated** | 2020-08-11 |

## Body

I have written a little more unit tests for the sympy.stats package but I don't think they're worthy as a pull request yet.

I really love the idea of the `StochasticProcesses`  module and I will certainly try to work on it when I have time. I have some ideas for the Discrete Markov Chain in the future. But right now, I really want the `WienerProcess` class to be perfect so I can begin brainstorming for an `ito_calculus` package (something that no other computer algebra system has as far as I know).

I would try to patch/implement these myself but I barely understand the workings of the whole stats package and I have little time. I'll try working on it a bit nonetheless.

In future, should I try submitting new unit tests as PRs?

I know this should probably be a new issue, but, what is the general stance on type hints when function arguments should only be one or two different types?

Here are some of the tests that I have tried. Not all of them are bugs but they are still what comes naturally.
```python
# __version__ == 1.7.dev
from sympy.stats import *
from sympy import symbols, S, Contains, Interval


def sample_iterator_bug():
    r"""probably a similar problem with drv.py.
    The library function seems not to be working since the general workflow for scipy is
    `from scipy import stats`.  Not sure why it wasn't picked up in the unit tests.

    sympy\sympy\stats\frv.py line 382, in _sample_scipy
    scipy_rv = scipy.stats.rv_discrete(name='scipy_rv', values=(x, y))
    AttributeError: module 'scipy' has no attribute 'stats'
    """
    X = DiscreteUniform("X", {1: 0.5, 2: 0.5})
    iterator = sample_iter(X, numsamples=3)
    print(list(iterator))


def wiener_process_at_0():
    # https://en.wikipedia.org/wiki/Wiener_process#Characterisations%20of%20the%20Wiener%20process
    W = WienerProcess("W")

    # desired workings
    # print((W(0) == 0) or (P(W(0) == 0) == 1))
    # Update 2: seeing issue #19939
    # The official `almost surely` definition should have come into play. Apologizes for any confusion.
    print((W(0) == 0) or (limit(P((-epsilon < W(0)) & (W(0) < epsilon)), epsilon, 0, dir='+') == 1))

    # a compromise
    print(P((-0.00001 < W(0)) & (W(0) < 0.0001)))


def wiener_process_probability_bug():
    """Show P(W(1) > 0 and W(2) > 0) == 3/8

    I couldn't find this example online but I have the proof from my notes. Too bad this proof is
    unnecessarily complicated.

    References:
        .. [1] https://drive.google.com/file/d/1uN61rgJs6GF8DZjxaRl5GPxfqeOmvTFP/view?usp=sharing
    """
    W = WienerProcess("W")
    t1, t2 = symbols("t1 t2", nonnegative=True)

    p1 = P((W(1) > 0) & (W(2) > 0))
    p2 = P((W(t1) > 0) & (W(t2) > 0),
           Contains(t1, Interval(1, 1)) & Contains(t2, Interval(2, 2)))

    print(p1, p2, S(3) / 8)
    assert p1 == p2 == S(3) / 8


def wiener_process_probablility_bug2():
    r"""
    sympy\sympy\stats\rv.py", line 461, in probability
    pdf = self.domain.integrate(self.pdf, symbols, **kwargs)
    AttributeError: 'ProductContinuousDomain' object has no attribute 'integrate'
    """
    W = WienerProcess("W")
    t1, t2 = symbols("t1 t2", nonnegative=True)
    p3 = P((W(t1) > 0) & (W(t1 + 1) > 0))  # probably a problem since `t1 + 1` is not a symbol
    # assert p3 == S(3) / 8
    # Edit: should not be S(3) / 8
    # It is something more complicated but the main goal is not to give an error.

def nice_to_have():
    """
    sympy\sympy\stats\rv.py", line 201, in compute_density
    raise NotImplementedError()
    NotImplementedError
    """
    x = symbols("x")
    W = WienerProcess("W")

    # I understand this is intentional but it would be
    # nice to have this kind of functionality.
    t, h = symbols("t h", nonnegative=True)
    increment = W(t + h) - W(t)
    print(E(increment))
    print(density(increment)(x))
```
@Smit-create 
