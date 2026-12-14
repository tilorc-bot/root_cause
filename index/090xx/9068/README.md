# 9068: Improve MV Derivative support in collect

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#9068](https://github.com/sympy/sympy/issues/9068) |
| **State** | open |
| **Labels** | `simplify` |
| **Opened** | 2015-02-27 |
| **Updated** | 2020-02-14 |

## Body

I am trying to do a collect on an expression with higher order derivatives and I get an exception when I try to do the collect.

The guts of the code are shown here (in Ipython cell):

``` python
b_i, tau, delta = symbols('b_i, tau, delta')
Delta = symbols('Delta', cls=Function)(tau, delta)

def deriv(idel, itau):
    dd = diff(diff(Delta**b_i, tau, itau), delta, idel)
    dd = use(dd, collect, 2, args = (Delta,))
    display(Math(latex(dd)))

for n in range(1,5):
    for itau in range(0,n+1):
        deriv(itau, n-itau)
```

Or in sympy live, follow this link: http://live.sympy.org/?evaluate=%0Ab_i%2C%20tau%2C%20delta%20%3D%20symbols%28%27b_i%2C%20tau%2C%20delta%27%29%0ADelta%20%3D%20symbols%28%27Delta%27%2C%20cls%3DFunction%29%28tau%2C%20delta%29%0A%0Adef%20deriv%28idel%2C%20itau%29%3A%0A%20%20%20%20dd%20%3D%20diff%28diff%28Delta**b_i%2C%20tau%2C%20itau%29%2C%20delta%2C%20idel%29%0A%20%20%20%20dd%20%3D%20use%28dd%2C%20collect%2C%202%2C%20args%20%3D%20%28Delta%2C%29%29%0A%20%20%20%20print%28dd%29%0A%0Afor%20n%20in%20range%281%2C5%29%3A%0A%20%20%20%20for%20itau%20in%20range%280%2Cn%2B1%29%3A%0A%20%20%20%20%20%20%20%20deriv%28itau%2C%20n-itau%29%0A

