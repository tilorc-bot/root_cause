# 19837: Plot command can draw at too few points even for trivial smooth functions, especially at small domains

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#19837](https://github.com/sympy/sympy/issues/19837) |
| **State** | open |
| **Labels** | `plotting` |
| **Opened** | 2020-07-24 |
| **Updated** | 2020-07-25 |

## Body

Run the following commands in an interactive SymPy session:

```
c=x**(y-1)*y
lc=log(c)
plot(lc.subs(y,3),xlim=(0,1),ylim=(-10,0))
```

You will see that the plot is not smooth, even if the underlying function is.  It appears that because the plotting domain (given by `xlim`) is so small, SymPy chooses very few points to evaluate the function at, even though the function is so trivial.  Moreover, the adaptive plotting is nondeterministic as the plot changes noticeably with each run.

Setting `adaptive` to `False` and setting `nb_of_points` did not improve the situation:

```
plot(lc.subs(y,3),xlim=(0,1),ylim=(-10,0),adaptive=False,nb_of_points=200)
```
