# 18455: Improve singularity handling for plots

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#18455](https://github.com/sympy/sympy/issues/18455) |
| **State** | open |
| **Labels** | `plotting` |
| **Opened** | 2020-01-25 |
| **Updated** | 2021-06-03 |

## Body

```python3
x = Symbol('x')
plot(tan(x))
```
![image](https://user-images.githubusercontent.com/34944973/73118503-5f058e80-3f98-11ea-81e7-b4152cd3d8d6.png)

```python3
x = Symbol('x')
plot(tan(x), ylim=(-10, 10))
```

![image](https://user-images.githubusercontent.com/34944973/73118512-7fcde400-3f98-11ea-8c40-fdc835b3d0d9.png)

And both are not a good output.

I don't think that `matplotlib` or `numpy` are responsible for these sort of problems, but I'd expect sympy to plot something meaningful because it can have educational usage for exploring functions that people are not familiar with.

Plotting any arbitrary math expression into something meaningful can be a very difficult problem. But I'd expect that this problem can be divided, to use some information about symbolic derivatives or numeric roots (If they can be cheaply computed), and use statistical information from the numeric data if computing symbolic things are expensive. But let's see if there are some reasonable methods studied to use
