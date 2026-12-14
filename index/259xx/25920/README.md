# 25920: solve() infinite loop + how to check if an equation is solveable?

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#25920](https://github.com/sympy/sympy/issues/25920) |
| **State** | open |
| **Labels** | `Performance`, `solvers.solve` |
| **Opened** | 2023-11-22 |
| **Updated** | 2023-11-29 |

## Body

The [formula for degrees of freedom for the Welch t-test](https://www.datanovia.com/en/lessons/types-of-t-test/unpaired-t-test/welch-t-test/#formula) is given below.

$$
\large
\text{df} = \frac{
\left(\frac{v_1}{n_1} +\frac{v_2}{n_2}\right)^2
}{
\frac{v_1^2}{n_1^2(n_1-1)}
+
\frac{v_2^2}{n_2^2(n_2-1)}
}
$$

In the past, sympy has not been able to solve this equation for any of the right-hand-side variables; for all four variables, sympy 1.1.1 had raised a `NotImplementedError`.  Recently (using 1.12) it can solve for $v_1$ and $v_2$:

```python
>>> eq = Eq(
          sympify("df"),
          sympify("(v1/n1+v2/n2)^2/(pow(v1,2)/(pow(n1,2)*(n1-1))+pow(v2,2)/(pow(n2,2)*(n2-1)))")
    )

>>> solve(eq, "v1")
[0]: (the latex output)

>>> str(_[0])  # the first solution
[1]: 'n1*v2*(-sqrt(-df*(n1 - 1)*(n2 - 1)*(df - n1 - n2 + 2))*(df - n1 + 1) + (n1 - 1)*(df*n2 - df - n1*n2 + n1 + n2 - 1))/(n2*(df - n1 + 1)*(df*n2 - df - n1*n2 + n1 + n2 - 1))'

>>> # similar for "v2"
```

Coming to the main point of this issue: `solve()`-ing for $n_1$ or $n_2$ no longer raises a `NotImplementedError`, but also does not return a result in any reasonable amount of time (>10 minutes).

The degrees-of-freedom equation served well as an example, but I am looking for a more general approach to this problem, which is sympy erroneously thinking it can solve an equation and letting `solve()` running forever. 

It is desirable that either 
1. I can check if an equation is solveable algebraically for a given symbol; or
2. sympy can detect the "unsolveability" and still throw a `NotImplementedError`.

If there is a general solution to either of the above points (so that it can be applied to any future equation), I'd be grateful to hear them.  Thank you in advance. 

-- Rijk
