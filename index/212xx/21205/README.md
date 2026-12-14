# 21205: Memory leak

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#21205](https://github.com/sympy/sympy/issues/21205) |
| **State** | open |
| **Labels** | `plotting` |
| **Opened** | 2021-03-31 |
| **Updated** | 2021-04-11 |

## Body

I call plot() metod many times:
```
def graph(expression):
    image = plot(expression, show=False)
    image.save("graph.png")

while True:
    graph("x**3+8")
```
And memory starts to fill up by 4-6 mb per iteration.
does sympy have cleaning methods?
UPD: I looked through the documentation, I could not find what I needed ...
