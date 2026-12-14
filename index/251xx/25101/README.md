# 25101: solution set of sin(x)=0 is not simplified, presented as union of two sets

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#25101](https://github.com/sympy/sympy/issues/25101) |
| **State** | open |
| **Labels** | `solvers.solveset` |
| **Opened** | 2023-05-02 |
| **Updated** | 2023-05-02 |

## Body

The following sets up an equation $sin(x)=0$

`eq = sympy.Eq(sympy.sin(x), 0)`

The following asks simpy's solveset solver to solve this equation.

`sympy.solveset(eq, x)`

The result is:

`{2nπ∣n∈Z}∪{2nπ+π∣n∈Z}`

This could be simplified. My attempt is as follows:

`sympy.solveset(eq, x).simplify()`

which gives...

`{2nπ∣n∈Z}∪{π(2n+1)∣n∈Z}`

This is still not as simple as **{nπ∣n∈Z}**

Is it worth fixing this for a very common test example $sin(x)=0$ ?
