# 26998: Custom Function defining distributive property for operator

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#26998](https://github.com/sympy/sympy/issues/26998) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2024-08-26 |
| **Updated** | 2024-08-26 |

## Body

I'm writing a custom function where I want any derivative acting on the function to be distributed to the arguments of the function. 

From the example here: https://docs.sympy.org/latest/guides/custom-functions.html#custom-functions-differentiation
It's not clear how to do that. 

First, it's definitely not clear how to obtain the symbol the function is to be differentiated by. What is the point of having `argindex`, if the function can have multiple symbols in one argument? 

For example, say I have a function: 

```
class SomeFun(Function):
    @classmethod

    def eval(cls, x, y=1, *args):
        return None
    
    #if derivative is taken it should be distributed to the inside argument
    # def fdiff(self, argindex=1):
    #     # argindex indexes the args, starting at 1
    #     return SomeFun(diff(self.args[0], differentiate_by_this_symbol))
    
    
    def _latex(self, printer):
        m = self.args
        ms = '' 
        for ar in m[:-1]:
            ms = ms + printer._print(ar) + "," 
        ms = ms + printer._print(m[-1])
        
        return r'\sum{\left( %s \right)}' % (ms)
```

What I want is that the following:

`diff( SomeFun(x*t*tau0+c*chi0), chi0) `

should give: 

`SomeFun( diff(   x*t*tau0+c*chi0), chi0  )  )`

