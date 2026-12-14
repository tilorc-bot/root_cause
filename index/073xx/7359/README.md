# 7359: Implement rational function approximation

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#7359](https://github.com/sympy/sympy/issues/7359) |
| **State** | open |
| **Labels** | `Enhancement`, `Uncategorised` |
| **Opened** | 2014-04-01 |
| **Updated** | 2019-04-07 |

## Body

This is implemented by `MiniMaxApproximation` in Mathematica, see:

http://reference.wolfram.com/mathematica/FunctionApproximations/tutorial/FunctionApproximations.html
http://reference.wolfram.com/mathematica/FunctionApproximations/ref/MiniMaxApproximation.html

This is used when you want to write a function that numerically evaluates `log_gamma` or `erf` functions. For example, you can look at `erf` function implementation in gfortran [here](https://github.com/mirrors/gcc/blob/c2e306f5efb32b7eed856a1844487cff09aa86ac/libgfortran/intrinsics/erfc_scaled_inc.c#L63).

Another example from [here](https://github.com/certik/hfsolver/blob/master/src/special_functions.f90): you want to evaluate

``` fortran
r = (3/x**2 + 1)*sinh(x) - 3/x*cosh(x)
r = r * sqrt(2/(pi*x)) / exp(x)
```

but the two numbers `(3/x**2 + 1)*sinh(x)` and `3/x*cosh(x)` are almost the same, so the numerical cancellation forbids direct evaluation for small `x`. For example:

```
In [12]: x = 0.001

In [13]: 3/x*cosh(x)
Out[13]: 3000.001500000125

In [14]: (3/x**2 + 1)*sinh(x)
Out[14]: 3000.0015000001918

In [15]: (3/x**2 + 1)*sinh(x) - 3/x*cosh(x)
Out[15]: 6.684786058031023e-11
```

But the correct answer is (using SymPy):

```
In [24]: from sympy import sinh, cosh, S

In [25]: x = S(1)/1000

In [26]: ((3/x**2 + 1)*sinh(x) - 3/x*cosh(x)).n()
Out[26]: 6.66666714285716e-11
```

But the problem is that this is using a symbolic answer and evaluating it with arbitrary precision and automatic cancellation tracking implemented in SymPy. If you want this to be very fast, the best is to use double precision, but then one has to use rational function approximation. Here is the final code in Fortran:

``` fortran
        ! r = (3/x**2 + 1)*sinh(x) - 3/x*cosh(x)
        ! r = r * sqrt(2/(pi*x)) / exp(x)
        if (x < 0.4_dp) then
            r = x**3/15 + x**5/210 + x**7/7560 + x**9/498960 + &
                x**11/51891840 + x**13/7783776e3_dp
            r = r / exp(x)
        else if (x < 3.5_dp) then
            r = (2.53492679940778614368716713944e-12_dp + &
                    x*(-4.54239143359406142775391525584e-11_dp + &
                    x*(3.74155600551604503226833667911e-10_dp + &
                    x*(0.0666666647818812413079530441494_dp + &
                    x*(0.00828258168209346350068333077357_dp + &
                    x*(0.00316314651226673854191486006661_dp + &
                    x*(0.000312916425508586674670599989463_dp + &
                    (0.0000347881775004914918533122949261_dp + &
                    1.78379773794153349607916665442e-6_dp*x)*x)))))))/ &
                (1. + x*(1.12423862743404991052489502731_dp + &
                    x*(0.600257501089318988530867089925_dp + &
                    x*(0.20062393658095786500607161529_dp + &
                    x*(0.0464529738128345227818430451247_dp + &
                    x*(0.00775200781581904134897323422714_dp + &
                    x*(0.000932283869002308809130049094732_dp + &
                    (0.0000765450448110628850893821308195_dp + &
                    3.64978189893775492541031628736e-6_dp*x)*x)))))))
        else if (x < 8) then
            r = (-0.0500329770733375148059871692299_dp + &
                    x*(0.225443974816227263854027844348_dp + &
                    x*(-0.490706738714676572173733908052_dp + &
                    x*(0.754739228306267786750520915722_dp + &
                    x*(-0.0229222956512753039643375612586_dp + &
                    x*(0.0417199171935382735527783646423_dp + &
                    x*(0.00129242688582393560040014185308_dp + &
                    (0.000436655909016956929989211236885_dp + &
                    0.0000544588062620298286123134699247_dp*x)*x)))))))/ &
                (1 + x*(11.1481461018360358000411784178_dp + &
                    x*(2.95111664564331863128521306942_dp + &
                    x*(2.07069035717497213861002964422_dp + &
                    x*(0.212130624675779325122087859297_dp + &
                    x*(0.0985267048591193186479900210954_dp + &
                    x*(0.00581026870781213052737501655128_dp + &
                    (0.00120128946303470807826705767304_dp + &
                    0.000108903528444754760503502120599_dp*x)*x)))))))
        else if (x < 20) then
            r = ((3/x**2 + 1)*sinh(x) - 3/x*cosh(x)) / exp(x)
        else
            r = (3/x**2 - 3/x + 1) / 2
        end if
```

These numerical coefficients of the rational function were calculated using Mathematica. It would be nice to do this using SymPy.

The algorithm is roughly as follows:
- Choose an accuracy (e.g. `eps=1e-15`) for the rational function versus exact function
- Choose the order of numerator and denumerator, above it is 9 and 8.
- Choose interval [a, b], initially a = 0, and `b` is close to 0.
- Loop:
  - Call `MiniMaxApproximation` on [a, b], which returns the best approximation
  - Extend the right hand side `b` of the interval, as we do that, the error will be increasing, so we keep extending `b` until we hit the error `eps` (extending any further would raise the error above `eps`, so we don't want that)
- Now we have the max interval [a, b], so we repeat the above for an interval [b, c] and extending "c".

In the Fortran example above, the intervals are [0, 0.4], [0.4, 3.5], [3.5, 8], [8, 20], [20, oo]. I have done this "interval optimization" by hand. It would be nice to automate this as well. Note that on the interval [0, 0.4] above, it is just using a taylor expansion, intervals [0.4, 3.5], [3.5, 8] use rational function approximation, interval [8, 20] uses the direct formula, as the numerical cancellation is below `eps` there, and finally the interval [20, oo] is using the asymptotic expansion. At the end, when the function is implemented, it needs to be tested against the exact function and one has to make sure that the total absolute error is below `eps` (and relative too --- this is determined by the stopping condition for the `b` in the loop above).

