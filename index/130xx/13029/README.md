# 13029: with gens, time taken for sqf increases orders of magnitude faster than factor as input size increases

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#13029](https://github.com/sympy/sympy/issues/13029) |
| **State** | open |
| **Labels** | `Performance`, `polys` |
| **Opened** | 2017-07-23 |
| **Updated** | 2019-03-05 |

## Body

As the title says, certain expressions/polys given to `sqf`, `sqf_part`, or `sqf_list` will take an extremely long time while `factor` will complete almost instantly. This happens **when gens are given and when those gens do not cover all the free symbols in the expression**. To demonstrate this, I wrote a function that generates random polynomials with increasing numbers of terms, numbers of symbols, and maximum degrees of the symbols:
```python
import random
import timeit
from sympy import *
variables = symbols("c0:30")

for max_degree in range(1, 10):
    for term_len in range(2, 10):
        for num_terms in range(1, 12):
            example = 1
            for i in range(0,num_terms):
                term = 1
                for var_i in range(0,term_len):
                    term = term*variables[var_i]**random.randrange(0,max_degree+1)
                example += term
            effective_vars = variables[0:term_len-1]
            print(num_terms, term_len, max_degree)
            print(example)
            print("Poly: " + str(timeit.timeit("Poly(example, *effective_vars)", globals=globals(), number=20)/20 ) )
            print("factor: " + str(timeit.timeit("factor(example, *effective_vars)", globals=globals(), number=20)/20 ) )
            print("sqf_part: " + str(timeit.timeit("sqf_part(example, *effective_vars)", globals=globals(), number=1) ) )
```
It calls `Poly`/`factor`/`sqf_part` with all the `cN` variables in the expression as gens except for the highest one. I left out the `Poly` times since they were always about the same.


expressions generated:
```
term_len = 4 and max_degree = 9, held constant
num_terms=1: c0**4*c1**7*c2**5*c3**3 + 1
num_terms=2: c0**2*c1**5*c2**6*c3**4 + c1**3*c2**6 + 1
num_terms=3: c0**8*c1**8*c2**9*c3**9 + c0**7*c1**9*c2**6*c3**2 + c0**5*c1**9*c2**5*c3**4 + 1
num_terms=4: c0**9*c1**8*c2**6*c3**9 + c0**3*c1*c2**8*c3**7 + c0**2*c1**9*c2**8*c3 + c0**2*c1**6*c3**7 + 1
num_terms=5: c0**9*c1**7*c2**9*c3**5 + c0**4*c1**8*c2**7 + c0**3*c2**5*c3**6 + c0*c1**4*c2**7*c3**9 + c0*c2*c3**6 + 1
```
time for `sqf_part` on these expressions (with all vars except the last given as gens):
```
0.005585051708198563
0.008640396283851715
5.797822030897322
157.32078409842097
1665.3505689891972
```
time for `factor`:
```
0.019488244145256496
0.020113572155741367
0.04567617040501233
0.04594434398109115
0.048024325401092936
```

Increasing by `max_degree` instead:
expressions:
```
num_terms=5 and term_len=4, held constant
max_degree=4: c0**4*c1**3*c2*c3**3 + c0**4*c1**2*c3**2 + c0**2*c1**2*c2**3*c3**2 + c0**2*c1*c2**2 + c2**3*c3**3 + 1
max_degree=5: c0**5*c1*c2**2*c3**4 + c0**5*c1*c2*c3**3 + c0**5*c2**2*c3**3 + c0**3*c1**2*c2**5*c3**4 + c0*c1**4*c3**3 + 1
max_degree=6: c0**6*c1**6*c2*c3**2 + c0**4*c1**6*c2**6 + c0**4*c1**2*c2**3*c3**6 + c0**2*c1**3*c2**3*c3**5 + c0*c1**2*c2**4*c3**3 + 1
max_degree=7: c0**7*c1**7*c2**6*c3**4 + c0**7*c1**5*c2*c3**5 + c0**5*c1**7*c2**2*c3**5 + c0**3*c1*c2**5*c3**4 + c0*c1**2*c3**4 + 1
max_degree=8: c0**4*c1**4*c2**2*c3 + c0**3*c1**7*c2**4*c3 + c0*c1**7*c2**4*c3**5 + c1**7*c2**6*c3**3 + c1**7*c2**2*c3**7 + 1
max_degree=9: c0**9*c1**7*c2**9*c3**5 + c0**4*c1**8*c2**7 + c0**3*c2**5*c3**6 + c0*c1**4*c2**7*c3**9 + c0*c2*c3**6 + 1
```
time for `sqf_part`:
```
0.20907855058612768
4.9521948953661195
28.013880357364542
250.03632725095667
0.3349873883926193
1665.3505689891972
```
time for `factor`:
```
0.029082071249467843
0.026380803605752588
0.03607805531373742
0.051397145144437675
0.03332920947977982
0.048024325401092936
```

The 4th time there for `sqf_part` isn't an error. It actually only takes that long for the expression (and I tried playing around with the expression to see if it was just a lucky one, but couldn't get it to hang for very long like the others).

I did a little bit of debugging to see where the bottleneck was in the function and it seems to spend the most time in `h = dmp_prem(f, g, u, K)` on line 520 (the one in the while loop) in polys.euclidtools.

It gets ever-increasing `f` and `g` monsters that look like this:
```
[[[32*c3**9, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0], [], [], [-224*c3**16 + 96*c3**6, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0], [128*c3**15, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0], [300*c3**14, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0], [384*c3**23 - 288*c3**13, 0, 0, 0, 0, 0, 0, 0, 0, 0], [-448*c3**22 + 288*c3**12, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0], [192*c3**21, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0], [300*c3**20, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0], [-288*c3**19, 0, 0, 0, 0, 0, 0], [-224*c3**28 + 288*c3**18, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0], [128*c3**27, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0], [], [], [96*c3**24, 0, 0, 0, 0, 0, 0, 0, 0], [32*c3**33, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0], [], [], [], [], [], [], [], [], [], [], [], [], [], [], []], [[48*c3**7, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0], [], [], [-344*c3**14, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0], [192*c3**13, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0], [], [480*c3**21 + 360*c3**11, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0], [-688*c3**20, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0], [288*c3**19, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0], [], [360*c3**17, 0, 0, 0, 0, 0, 0, 0], [-344*c3**26, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0], [192*c3**25, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0], [], [], [], [48*c3**31, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0], [], [], [], [], [], [], [], [], [], [], [], [], [], []], [[64*c3**4, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0], [], [-20*c3**12, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0], [-384*c3**11, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0], [256*c3**10, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0], [], [-40*c3**18, 0, 0, 0, 0, 0, 0, 0, 0, 0, 576*c3**18, 0, 0, 0, 0, 0, 0], [-768*c3**17, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0], [384*c3**16, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0], [], [-20*c3**24, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0], [-384*c3**23, 0, 0, 0, 0, 0, 0, 0, 0], [256*c3**22, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0], [], [], [], [64*c3**28, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0], [], [], [], [], [], [], [], [], [], [], [], []]]
```
I'm not sure if this is a problem with `dmp_prem` or the huge inputs it's getting. `factor` doesn't seem to go through any of these same routines as `sqf`. I highly suspect this issue has something to do with the term collecting that `Poly` does, which is also what causes #12998, because of the fact that it happens when some gens are given, but not when all are given. In fact, I found both of these bugs working with the same kinds of heavily-multivariate polynomials. I had to end up getting around them by just using `Poly(f).degree(var)` and `sqf_part(f)` (rather than `sqf_part(f, *variables)`), which works well enough but it would be nice to have factors removed which only contain symbols I'm not interested in.

I'm also getting similar issues with very multivariate polynomials with `cofactors` and `resultant`. With `cofactors`, it doesn't make a difference how it's inputed with regards to gens. I haven't looked into `resultant`. But both of these, and `sqf_part`, all seem to ultimately call `dmp_prem`, so that _might_ be the culprit, but I haven't looked into it very deeply.

Sympy version: 1.1.2dev0, Python 3.6 64-bit
