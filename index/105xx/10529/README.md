# 10529: plot3d_parametric_line doesn't plot constant functions.

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#10529](https://github.com/sympy/sympy/issues/10529) |
| **State** | open |
| **Labels** | `plotting` |
| **Opened** | 2016-02-05 |
| **Updated** | 2022-09-17 |

## Body

I've tried to plot a 3d particle path by using the Sympy`plot3d_parametric_line` function, but when I use a constant function (I mean, a integer number as `args`) I get a 0-dimension error. I tracked the problem in a `tree2str_translate` called inside of `Lambdifier` class. This method returns just a string with a number (representing this number) which cannot be correctly translated to lambda function later. In my case, I solved using a temporary solution below. Instead of translate directly the expr attribute, I tried to force a conversion of `str2tree` return in a float number, if this can be done we have a `np.full_like` function using the same shape of my single argument `args[0]`. Otherwise we get the translated string as usually we want.  So I decided ask for a better solution here.  

```
#expr.evalf() forces a numerical return 
try:                 
    tree = self.str2tree(str(expr.evalf())) 
    newexpr = "np.full_like(%s, %s)" % (args[0], float(tree))
except (ValueError, TypeError):    
    newexpr = self.tree2str_translate(tree)

```

