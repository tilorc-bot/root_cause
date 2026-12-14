# 16242: Region for the Fourier Transform existance

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#16242](https://github.com/sympy/sympy/issues/16242) |
| **State** | open |
| **Labels** | `integrals` |
| **Opened** | 2019-03-12 |
| **Updated** | 2021-01-18 |

## Body

This is an example problem, derived from a fourier transform problem 
(Where I manually reduced a unit step function multiplied)

<img src="https://user-images.githubusercontent.com/34944973/54192380-2a612380-44fb-11e9-9e63-4c7aa96ba39a.png" width="384px">

When I evaluate this integral, I get the following conditional expression

<img src="https://user-images.githubusercontent.com/34944973/54192583-ac514c80-44fb-11e9-9637-170b71d81582.png" width="384px">

However, in my opinion, the condition should be `im(w) < 1`, instead of `abs(arg(w) + pi/2) <= pi/2`, to make `exp(-t * (1 + I*w))` to converge on `t -> oo`.
Because when rewrited as `1 + I*w` -> `1 + I * (re(w) + I*im(w))` -> `1 - im(w) + I*re(w)`,
when the real part `1 - im(w)` is larger than zero, the exponential would approach zero, regardless of the imaginary part.

From the mathematica, it gives the result 

<img src="https://user-images.githubusercontent.com/34944973/54193047-9ee89200-44fc-11e9-83e4-021656f8cd4c.png" width="384px">

And I can quickly verify that both conditional are different, from this visual
<img src="https://user-images.githubusercontent.com/34944973/54193383-4796f180-44fd-11e9-9eda-0be08f314373.png" width="384px">

I can take an example of `1 + I/2`, which only belongs to the above region, and as you can see, the formula extends to the point.

<img src="https://user-images.githubusercontent.com/34944973/54193455-77de9000-44fd-11e9-8ba4-127e065e434d.png" width="384px">

Though the integral is not really 'wrong', it is also not very precise if this claim is right.
