# 19428: [GSoC Discussion] Adding Random Walks

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#19428](https://github.com/sympy/sympy/issues/19428) |
| **State** | open |
| **Labels** | `GSoC`, `stats` |
| **Opened** | 2020-05-26 |
| **Updated** | 2020-06-06 |

## Body

A random walk is a stochastic process, that describes a path that consists of a succession of random steps on some mathematical space such as the integers.
A random walk is a Discrete-time discrete-state stochastic process similar to Bernoulli Process, but the state space in Integers. 
General API for Random Walk can be much similar to Bernoulli Process.
```python
>>> R = RandomWalk('R', p=0.3, reward=3, loss=-2) 
>>> E(R[3])
...
>>> P(R[3] > 2)   
...
>>> R.path(start_position=4, steps=10) # random generated path with given dist. of reward and loss
...
>>> expr = R[1] + R[2] + R[4] + R[3]  
>>> P(Eq(expr, 3))
...
>>> given_expr = R[1] + R[2]
>>> P(expr > 5, given_expr < 4)
...
```
ping @czgdp1807 @Upabjojr @jmig5776 
