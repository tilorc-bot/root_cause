# 2994: improvements to new assumptions needed?

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#2994](https://github.com/sympy/sympy/issues/2994) |
| **State** | open |
| **Labels** | `assumptions` |
| **Opened** | 2014-03-04 |
| **Updated** | 2021-11-19 |

## Body

The following given None for a response. Does this mean that some implication has not been coded properly? i.e. is there an implication missing in ask.py that should handle what it means to be nonnegative or is this a known shortcoming of the new assumptions.

```
ask(Q.nonnegative(exp(I)**i),Q.imaginary(i))
ask(Q.nonnegative(i**(k)),Q.real(i)&Q.positive(k)&Q.integer(k)&Q.even(k))
ask(Q.nonnegative(i**2),Q.real(i)&Q.positive(k)&Q.integer(k)&Q.even(k))
ask(Q.nonpositive(i**2),Q.imaginary(i))
ask(Q.nonpositive(i**3),Q.imaginary(i))
ask(Q.nonpositive(i**4),Q.imaginary(i))
ask(Q.nonnegative(I**i),Q.imaginary(i))
```

