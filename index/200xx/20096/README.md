# 20096: Derivatives of symbols with implicit dependencies

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#20096](https://github.com/sympy/sympy/issues/20096) |
| **State** | open |
| **Labels** | `core` |
| **Opened** | 2020-09-16 |
| **Updated** | 2020-11-15 |

## Body

Some symbols have implicit dependencies on other symbols that is not kept track of in sympy. For example, if one defines an indexed y[i]=x[i]**2, then a derivative of y[i] w.r.t. x[i] should exist. Currently sympy provides to option for this to the best of my ability. On can use Derivative, however, one can then not evaluate the derivative of something like y[i]=exp(x[i]) as .doit() will simply result in 0.

I suggest a new ImplicitDerivative, which is a subclass of Derivative and takes an "implicit" keywork argument. This specifies implicit dependencies such as above in a dictionairy, where the key is any sympy object and the value is a list of sympy objects on which it depends.

Please give any suggestions

Todo:
using .doit() twice somehow fails and I am not sure how to fix it
Some way to specify that a sympy object depends on any object it is derived to (e.g. by giving None instead of a list in the implicit dict and correct parsing)
cleanup of code


```python
from sympy import Derivative,Function,symbols,preorder_traversal
class ImplicitDerivative(Derivative):


    def __init__(self,*args,**kwargs):

        self.dummy_counter={}
        
        impdep=kwargs.get('implicits',{})
        self.impdep=impdep
        d_name='x{0}'
        i_name='f{0}'
        implicits=list(impdep.keys())
        implicit_dummies={ implicit:self.get_dummy(i_name,Function) for implicit in implicits  }
        
        
        
        dependencies=list(impdep.values())
        s=[] # I tried with a list comprehension with two for loops but it got into some kind of infinite loop, don't know why
        for dep in dependencies:               
            s.extend(dep)

        dependencies=s
        dependency_dummies={ dependency:self.get_dummy(d_name,symbols) for dependency in dependencies  }

        #for future: check if some implicits are also dependencies
        implicit_dummies={ imp:implicit_dummies[imp](*list(map(lambda d:dependency_dummies[d] ,dep))) for imp,dep in impdep.items()   }
        
        self.originals=implicits+dependencies
        self.dummies=[implicit_dummies[implicit] for implicit in implicits] + [dependency_dummies[dependency] for dependency in dependencies]

    def doit(self,**hints):
        variable_count=[ (expr.subs(zip(self.originals,self.dummies)),i) for expr,i in self.variable_count]

        subbed=Derivative(self.expr.subs(zip(self.originals,self.dummies)), *variable_count, evaluate=False)
        subbed_doit=subbed.doit()
        doit=subbed_doit.subs(zip(self.dummies,self.originals))
        #finally sub Derivatives for ImplicitDerivatives:
        deriv_subs = [ (arg,ImplicitDerivative(arg.expr,*arg.variable_count,implicits=self.impdep)) for arg in preorder_traversal(doit) if isinstance(arg,sym.Derivative)]
        final=doit.subs(deriv_subs)
        return final
    
    def get_dummy(self,name,call):
        di=self.dummy_counter.get(name,0)
        while self.expr.has(call(name.format(di))):
            di+=1
        self.dummy_counter[name]=di+1
        
        return call(name.format(di))
    def _eval_derivative(self,*args,**kwargs):
        print('hi')
        return super()._eval_derivatives(self,*args,**kwargs)
```
```python
import sympy as sym
i=sym.Idx('i')
j=sym.Idx('j')
y=sym.IndexedBase('y')
x=sym.IndexedBase('x')
ddg=ImplicitDerivative(sym.tanh(y[i]),x[i],x[j],implicits={y[i]:[x[i],x[j]]})
ddg
ddg.doit()
ddg.doit().doit() #fails and becomes 0
```
