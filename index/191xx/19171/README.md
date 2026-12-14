# 19171: strange behavior with plot. Passing "show = False" breaks the plot

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#19171](https://github.com/sympy/sympy/issues/19171) |
| **State** | open |
| **Labels** | `plotting` |
| **Opened** | 2020-04-23 |
| **Updated** | 2020-04-23 |

## Body

```
import sympy as sy
from sympy import Symbol
from sympy.plotting import plot
from sympy.stats import Normal, cdf
from sympy import init_printing

def euro_vanilla_call_sym(S, X, T, r, sigma):
    N = Normal('x',0,1) # define random variable
    
    d1 = sy.ln(S/X) + ((r+0.5*sigma**2)*T)/(sigma*sy.sqrt(T))
    d2 = d1 - sigma*sy.sqrt(T)
    
    call = S*cdf(N)(d1) - X*sy.exp(-r*T) * cdf(N)(d2)
    
    return call
```
^^^ code for replication.
```
x = Symbol("x")
euro_price_var = euro_vanilla_call_sym(10,15,10,.02,x)
p = plot(euro_price_var, (x,0,2.1), xlabel="Stock_Price", ylabel="Option_Value")
fig = p._backend.fig
ax = p._backend.ax
ax[0].xaxis.set_label_coords(0.5,0)
ax[0].yaxis.set_label_coords(-.1,.5)

fig
```
Works but prints the plot twice which I don't want. So I thought this would fix it.

```
x = Symbol("x")
euro_price_var = euro_vanilla_call_sym(10,15,10,.02,x)
p = plot(euro_price_var, (x,0,2.1), xlabel="Stock_Price", ylabel="Option_Value", show=False)
fig = p._backend.fig
ax = p._backend.ax
ax[0].xaxis.set_label_coords(0.5,0)
ax[0].yaxis.set_label_coords(-.1,.5)

fig
```
Which then fails but the only thing that changed is I passed in `show=False`

--------
[![enter image description here][1]][1]


  [1]: https://i.stack.imgur.com/Ajajr.png
