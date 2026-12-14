# 19046: Can't do a certain integration which can be simply done via mathematica

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#19046](https://github.com/sympy/sympy/issues/19046) |
| **State** | open |
| **Labels** | `Wrong Result`, `integrals` |
| **Opened** | 2020-04-01 |
| **Updated** | 2020-04-02 |

## Body

I'm new using sympy and I use it to do integrations as a check of my derivations. I try a simple example and the result is correct

```python
x=Symbol('x')
gamma=Symbol('gamma',positive=True,real=True)
integrate(1/Abs(x+I*gamma)**2,(x,-oo,oo))
```
it gives me the right answer `pi/gamma`, However, when I try the following integral, it takes a long time and can't give me correct result

```python
x=Symbol('x',real=True)
gamma=Symbol('gamma',positive=True,real=True)
k_10=Symbol('k_10',positive=True,real=True)
integrate(1/((k_10+x)**2+gamma**2)/((k_10-x)**2+gamma**2),(x,-oo,oo))
```
mathematica can do this correctly and quickly as is shown below

![](https://raw.githubusercontent.com/knifelees3/my_pictures/master/picgoup/微信截图_20200401223731.png)

I hope I can use sympy to realize this but the result is not correct. Does anyone know the reason?

