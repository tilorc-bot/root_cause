# 15767: Double (denested) sum does not doit()

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#15767](https://github.com/sympy/sympy/issues/15767) |
| **State** | open |
| **Labels** | `concrete` |
| **Opened** | 2019-01-11 |
| **Updated** | 2019-01-23 |

## Body

(May be related to #5790)

There is an inconsistency (or maybe I do not get something) when evaluating the same sum written in two different ways:

    [k, l] = symbols('k l', cls=Idx)
    g = IndexedBase('g')
    K = symbols('K', type=Integer, real=True, positive=True)

    sum1 = summation(g[k]*summation(g[l],(l,k+1,K)),(k,0,K))
    sum2 = summation(summation(g[k]*g[l],(l,k+1,K)),(k,0,K))
    sum3 = summation(g[k]*g[l],(l,k+1,K),(k,0,K))
   
Now `sum1.subs(K,2).doit()` gives the expected

    (g[1] + g[2])⋅g[0] + g[1]⋅g[2]

while `sum2.subs(K,2).doit()` and `sum3.subs(K,2).doit()` gives

      2       2              
     ___     ___             
     ╲       ╲               
      ╲       ╲     g[k]⋅g[l]
      ╱       ╱              
     ╱       ╱               
     ‾‾‾     ‾‾‾             
    k = 0 l = k + 1          


I have also noted that `k`gets the correct value in the second summation of `sum1` if it is used, e.g. adding a function with `k`, so

    f = Function('f', real=True)
    sum4 = summation(g[k]*summation(f(k)*g[l],(l,k+1,K)),(k,0,K))
    sum4.subs(K,2).doit()

gives

    (f(0)⋅g[1] + f(0)⋅g[2])⋅g[0] + f(1)⋅g[1]⋅g[2]

Furthermore, as long as `k` is used before the second summation in `sum2` it expands as expected, so

    sum5 = summation(f(k)*summation(g[k]*g[l],(l,k+1,K)),(k,0,K))

gives

    (g[0]⋅g[1] + g[0]⋅g[2])⋅f(0) + f(1)⋅g[1]⋅g[2]

Finally, if the indices of `l` does not depend on `k` it works:

    sum6 = summation(summation(g[k]*g[l],(l,0,K)),(k,0,K))

gives

        2                                   2                     2
    g[0]  + 2⋅g[0]⋅g[1] + 2⋅g[0]⋅g[2] + g[1]  + 2⋅g[1]⋅g[2] + g[2] 



(In a sudden flash of inspiration I also tried out 

    sum4 = summation(g[k]*g[l],(k,0,K),(l,k+1,K))

but that gives the incorrect

        2                                        
       ___                                       
       ╲                                         
        ╲     (g[0]⋅g[l] + g[1]⋅g[l] + g[2]⋅g[l])
        ╱                                        
       ╱                                         
       ‾‾‾                                       
    l = k + 1  

so that can be left out as as error source.)                                  


