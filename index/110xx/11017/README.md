# 11017: Make integrate(1/(1-x), x) give -log(1 - x) instead of -log(x - 1)

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#11017](https://github.com/sympy/sympy/issues/11017) |
| **State** | open |
| **Labels** | `integrals` |
| **Opened** | 2016-04-15 |
| **Updated** | 2017-06-19 |

## Body

Hi,

I can't tell if this has already been reported, but when running this system:

```
pip freeze | egrep "jupyter|notebook|sympy|ipython"
ipython==4.0.1
ipython-genutils==0.1.0
jupyter==1.0.0
jupyter-client==4.1.1
jupyter-console==4.0.3
jupyter-core==4.0.6
notebook==4.0.6
sympy==1.0
```

And inputing the following:

```
x = symbols('x')
y = integrate(1/(1-x),x)
print(y)
```

The output is
`-log(x - 1)`

when the expected output is 
`-log(1 - x)`

