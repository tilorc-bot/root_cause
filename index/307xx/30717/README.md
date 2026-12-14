# 30717: PID controller stabilization

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#30717](https://github.com/sympy/sympy/issues/30717) |
| **State** | open |
| **Labels** | `physics.control` |
| **Opened** | 2026-10-10 |
| **Updated** | 2026-10-12 |

## Body

The `hurwitz_conditions` (https://docs.sympy.org/dev/modules/polys/reference.html#sympy.polys.polytools.Poly.hurwitz_conditions) method has been implemented in SymPy for some time now.
It works well, but is sometimes quite slow and returns nonlinear conditions, so I tried to find something better.

In this repo (https://github.com/leomanga/SymPID), using an algorithm from a paper (https://ieeexplore.ieee.org/abstract/document/609624), I found a way to generate linear conditions on the parameters $k_i$ and $k_d$ of a plant controlled by a PID.

Clearly, the possibility to have linear conditions is really useful, even if it will be needed to sample along the $k_p$ parameter.
The only downside of this algorithm is that, at one step, it is required to find the roots of a generated polynomial, and that could cause some approximation error, but I think it could be acceptable.

Here is an example of usage of the method compared to `hurwitz_conditions`:
```python
In [1]: from pid_stabilizer import *
In [2]: from sympy import *
In [3]: N = Poly(s**3 - 4*s**2 + s + 2, s)
    ...: D = Poly(s**5 + 8*s**4 + 32*s**3 + 46*s**2 + 46*s + 17, s)
In [4]: calculate_pid_stability_conditions_backtracking(N, D, kp_val=1)
Out[12]:
[[4*k_i,
  9.79986272952077*k_d - 17.7851537202749*k_i + 67.8805686424856,
  -957.746415737996*k_d + 275.08906821953*k_i + 3353.83837253886,
  18499402.4848295*k_d - 297010.148840218*k_i + 137824179.711319]]

In [5]: pp = build_closed_loop_characteristic_poly(N, D, kp=1)[0]
In [6]: pp
Out[6]: Poly(s**6 + (kd + 8)*s**5 + (33 - 4*kd)*s**4 + (kd + ki + 42)*s**3 + (2*kd - 4*ki + 47)*s**2 + (ki + 19)*s + 2*ki, s, domain='ZZ[kd,ki]')

In [7]: pp.hurwitz_conditions()
Out[18]:
[kd + 8,
 -4*kd**2 - ki + 222,
 -6*kd**3 - 247*kd**2 + 64*kd*ki - 639*kd - ki**2 + 444*ki + 6468,
 -12*kd**4 - 1080*kd**3 + 1186*kd**2*ki - 10341*kd**2 - 268*kd*ki**2 + 7695*kd*ki + 972*kd + 4*ki**3 - 1839*ki**2 - 8421*ki + 171585,
 -228*kd**4 - 234*kd**3*ki - 20520*kd**3 + 1392*kd**2*ki**2 + 33003*kd**2*ki - 196479*kd**2 - 396*kd*ki**3 - 2745*kd*ki**2 + 196353*kd*ki + 18468*kd + 6*ki**4 - 2583*ki**3 - 92394*ki**2 - 464238*ki + 3260115,
 2*ki]
```

I think it would be beneficial to add this method to the `physics.control` module. I would be happy to hear some thoughts.
