# 10381: Problem with tensor contraction

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#10381](https://github.com/sympy/sympy/issues/10381) |
| **State** | open |
| **Labels** | `tensor` |
| **Opened** | 2016-01-10 |
| **Updated** | 2019-03-20 |

## Body

Hi Guys,

I found a strange problem with the tensor module, I am trying to test some simple contraction with a lorentz metric, you can see the sample code below:

``` python
from __future__ import division                                                                                   
from sympy import *
from sympy.tensor.tensor import *

Lorentz=TensorIndexType('Lorentz',eps_dim=4,dummy_fmt='L')
p,n=tensorhead('p,n',[Lorentz],[[1]])
a,b,c,d=tensor_indices('a,b,c,d',Lorentz)
E,px,py,pz=symbols('E,p_x,p_y,p_z',real=True)
Lorentz.data=[1,-1,-1,-1]
p.data=[E,px,py,pz]
n.data=[1,0,0,-1]

print Lorentz
Lorentz.metric.data=Lorentz.data

print simplify((Lorentz.metric(a,b)*Lorentz.metric(c,d)*n(-a)*n(-b)*p(-c)*p(-d)).data)
print simplify((Lorentz.metric(a,c)*Lorentz.metric(b,d)*n(-a)*n(-b)*p(-c)*p(-d)).data)
print simplify((Lorentz.metric(a,b)*n(-a)*n(-b)*Lorentz.metric(c,d)*p(-c)*p(-d)).data)
```

Basically I am trying to calculating $g^{ab} g^{cd} n_a n_b p_c p_d$, where g is the usual diagonalized Lorentz metric, p is an arbitrary vector and n is a explicitly light-like ($g^{ab} n_a n_b = 0$). However as you can see from the code, the contraction is not zero with sympy, the result is equivalent to the different contraction(line 17), which should be non-zero but sympy think it is zero. line 18 shows if I write the expression in a different order, $g^{ab} n_a n_b g^{cd} p_c p_d$, the evaluation gives the correct zero. I tested the code with sympy 0.7.6.1 and python 2.7 on a Gentoo and an Arch, did not tested with older versions though.

