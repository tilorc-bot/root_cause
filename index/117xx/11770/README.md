# 11770: Possible to compute algebraic integrals with (transcendental) risch algorithm?

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#11770](https://github.com/sympy/sympy/issues/11770) |
| **State** | open |
| **Labels** | `integrals` |
| **Opened** | 2016-10-26 |
| **Updated** | 2016-10-26 |

## Body

I had discussed this privately with @jksuom a bit. 

The currently implemented Risch algorithm only works with purely transcendental extensions. The code explicitly bails when an algebraic extension such as `exp(log(x)/2)` (`= sqrt(x)`) is encountered (except when it can be represented as a rational function, e.g., `exp(log(x)*2)` works just fine, and is automatically converted to `x**2`). 

However, it seems it may be able to actually compute integrals like this, at least in some cases. Any `NonElementaryIntegralException` should be ignored, since those rely on theory that assumes transcendental extensions.

Here, I'll manually create a differential
extension for `sqrt(x) = exp(log(x)/2)` (since creating it the normal way would give an error):

```
In [13]: DE = DifferentialExtension(extension={"D": [Poly(1, x),
Poly(1/x, t1), Poly(t2/(2*x), t2)], "Tfuncs": [Lambda(x, log(x)),
Lambda(x, exp(t1/2, evaluate=False))]})
```

Now if I try to integrate `t2 = sqrt(x)`, it fails (the `False` means it thinks it's not elementary):

```
In [14]: integrate_hyperexponential(Poly(t2, t2), Poly(1, t2), DE)
Out[14]: (0, Integral(sqrt(x), x), False)
```

(I don't know why, but even though I use `evaluate=False` in my `TFuncs`
it still evaluates)

But if I try to integrate `1/t2 = 1/sqrt(x)` it works

```
In [15]: integrate_hyperexponential(Poly(1, t2), Poly(t2, t2), DE)
Out[15]: (2*sqrt(x), 0, True)
```

and if I invert this (using the fact that `1/t2 = t2/x`), the one works
and the other doesn't

```
In [16]: integrate_hyperexponential(Poly(t2, t2), Poly(x, t2), DE)
Out[16]: (0, Integral(1/sqrt(x), x), False)

In [18]: integrate_hyperexponential(Poly(x, t2), Poly(t2, t2), DE)
Out[18]: (2*x**(3/2)/3, 0, True)
```

(just to verify that the answers are correct):

```
In [19]: integrate(sqrt(x), x)
Out[19]:
   3/2
2⋅x
──────
  3

In [20]: integrate(1/sqrt(x), x)
Out[20]: 2⋅√x
```

So in this case, when it works, it works. When it fails, it's no
indication of real nonelementaryness. But it's extremely dependent on
the form of the input (to be fair, all existing algorithms in SymPy
have that problem with algebraic integrals). And obviously the code
paths for these integrals are relatively simple (there's no
logarithmic part, it's a polynomial in t2, etc.).  I haven't tried more complicated integrals yet.

The real issue here: I have no idea if
some other example would produce a completely wrong result, or loop
forever. So we'd need to check the theory carefully, to make sure that the only real consequence throughout the algorithm of assuming transcendental extensions is the proof nonelementaryness.

Of course, if we actually implement the algebraic (and mixed transcendental-algebraic!) case for the Risch algorithm, this becomes moot. But that's a considerably more difficult task. If it's actually possible to compute a large class of algebraic integrals "by accident" with the existing algorithms, then that would be a boon, as those are currently one of the weakest parts of SymPy's integration suite. 

