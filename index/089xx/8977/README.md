# 8977: fourier_transform evaluates insufficiently well. 

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#8977](https://github.com/sympy/sympy/issues/8977) |
| **State** | open |
| **Labels** | `integrals` |
| **Opened** | 2015-02-12 |
| **Updated** | 2019-03-22 |

## Body

#8849 partly addressed the issue I am finding.

Problem #1:

```
W1 = simplify(fourier_transform(exp(-x**2/2),x,k))
W2 = simplify(integrate(exp(-x**2/2)*exp(-I*k*x), (x,-oo,oo)))
W1, W2, W1 == W2
```

This evaluates to:

```
(sqrt(2)*sqrt(pi)*exp(-2*pi**2*k**2), sqrt(2)*sqrt(pi)*exp(-k**2/2), False)
```

W1 is not equal to W2, which is correct. 

Problem # 2.
Similarly, another fairly standard proof with Fourier is for e^-ax:

```
W1 = simplify(fourier_transform(exp(-a*x),x,k)).subs({k:Dummy('k',positive=True), a:Dummy('a')})
W2 = simplify(integrate(exp(-a*x)*exp(-I*k*x), (x,0,oo))).subs(
        {k:Dummy('k',positive=True), a:Dummy('a')})
W1, W2
```

The result returns false for comparison. 
W1 evaluates as 0, which I suspect is due to the domain being -oo to oo, which is not sensible as a filtering function, where one would have the addition of e^ax for -oo to 0. 
W2 evaluates as : 

```
'\\begin{cases} \\frac{1}{a + k i} & \\text{for}\\: \\left\\lvert{\\operatorname{
periodic_{argument}}{\\left (a,\\infty \\right )}}\\right\\rvert < \\frac{\\pi}{2}
\\\\\\int_{0}^{\\infty} e^{x \\left(- a - k i\\right)}\\, dx & \\text{otherwise} \\end{cases}'
```

Because I don't know why the fourier transform function produces these results, I am not sure whether this is a bug or due to incorrect commands on my part. 

