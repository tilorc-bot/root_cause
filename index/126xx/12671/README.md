# 12671: handling log(cosh(x)) for large x

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#12671](https://github.com/sympy/sympy/issues/12671) |
| **State** | open |
| **Labels** | `core.evalf`, `external`, `functions` |
| **Opened** | 2017-05-24 |
| **Updated** | 2026-06-06 |

## Body

I am trying to plot something containing log(cosh(x)) with large x which sympy somehow does plot, but it tells me to report a bug.
/usr/lib/python3.5/site-packages/sympy/plotting/experimental_lambdify.py:230: UserWarning: The evaluation of the expression is problematic. We are trying a failback method that may still work. Please report this as a bug.

The problem with the resulting plot is that it is not exactly symmetric even though it should be.
I suppose the problem is that cosh(1000) is very large, but taking the logarithm afterwards yields something reasonable, log(cosh(1000)) \approx 1000.

I have included a minimal working example.
In the example you will also see a slightly modified version: sign(x)*x + log(exp(-sign(x)*2*x)+1) - log(2).



Mathematically those expressions are identical for real x, but sympy does not notice that and thus does not properly simplify the expression.
In the example one can also see a difference plot for those equivalent expressions. Please note that this plot is not deterministic, i.e. it changes every execution.
For comparison I did include a numpy plot, especially to show the behaviour for small x.

MWE:

    import sympy as sym
    
    class log_cosh(sym.Function):
        nargs=1
    
        @classmethod
        def eval(cls, x):
            return sym.log(sym.cosh(x))
    
    class replacement(sym.Function):
        nargs=1
        
        @classmethod
        def eval(cls, x):
            return sym.sign(x)*x + sym.log(sym.exp(-sym.sign(x)*2*x)+1) - sym.log(2)
    
    x = sym.symbols('x', real=True)
    p1 = sym.plot(log_cosh(x), (x,-1000,1000), show=False)
    p2 = sym.plot(replacement(x), (x,-1000,1000), show=False)
    p2[0].line_color = (0.9, 0, 0)
    p1.extend(p2)
    p1.show()
    p3 = sym.plot(log_cosh(x)-replacement(x), (x,-1000,1000))
    
    #The following should evaluate to 0, numerical values for comparison
    print(sym.simplify(log_cosh(x)-replacement(x)))
    print(sym.N(log_cosh(1000)))
    print(sym.N(replacement(1000)))
    print(sym.N(log_cosh(1000)-replacement(-1000)))
    
    #now numpy for comparison
    import numpy as np
    import matplotlib.pylab as plt
    
    def np_replacement(x):
        return np.sign(x)*x + np.log(np.exp(-np.sign(x)*2*x)+1) -np.log(2)
    
    np_x = np.linspace(-1000,1000,100001, endpoint=True)
    plt.plot(np_x, np_replacement(np_x))
    plt.show()

