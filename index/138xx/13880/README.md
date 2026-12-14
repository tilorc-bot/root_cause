# 13880: Add evaluation of n-th order derivatives of certain functions

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#13880](https://github.com/sympy/sympy/issues/13880) |
| **State** | open |
| **Labels** | `calculus` |
| **Opened** | 2018-01-10 |
| **Updated** | 2019-02-27 |

## Body

The current behavior is that `diff` always returns unevaluated when an order of derivative is unspecified. 
```
>>> diff(exp(2*x), (x, n))
Derivative(exp(2*x), (x, n))
```
Ideally that would return `2**n * exp(2*x)`. In general, n-th order derivative can be evaluated in closed form for any expression of the form `x**k * exp(a*x)` hence of a linear combination of such expressions. I just did it by hand: `diff(x**k * exp(a*x), (x, n))` is equal to 
```
a**(n-k) * factorial(k) * exp(a*x) * Sum(binomial(n, k-j) * a**j x**j / factorial(j), (j, 0, k))
```
(Perhaps there is a more clever way to represent this, but this is what I got.) So if k is a given nonnegative integer, this is a reasonable explicit formula with the number of terms independent of the order n. 

I imagine things working as:

1. in `doit` method of the Derivative, detect the presence of undetermined order and direct evaluation to another place (since the normal algorithm, applying `fdiff` etc in a loop, won't help here)
2. Normalize the expression so that it's the sum of terms x**k * exp(a*x) with coefficients independent of x. If it cannot be brought to this form, return unevaluated.
3. Return the derivative. If the input has several terms with the same exponential (like `(x**2 + x + 2)*exp(2*x))`) there will be multiple instances of x**j * exp(a*x) with the same j; combine those (though they probably will be combined automatically by SymPy building an Add expression). 

The above can be applied more generally to combinations of `x**k * exp(a*x) * sin(b*x) ` and `x**k * exp(a*x) * cos(b*x)` by turning trigonometric functions to complex exponential form. The output will have complex numbers then, although the expression is real. An alternative is returning  Piecewise with Mod(n, 4) == 0, Mod(n, 4) == 1, Mod(n, 4) == 2, Mod(n, 4) == 3, where complex exponentials are brought back to real form. But I'm not sure this is better than just leaving complex exponential form in. 
