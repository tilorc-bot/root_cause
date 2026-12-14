# 12276: Fixing Systems in ODE.py

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#12276](https://github.com/sympy/sympy/issues/12276) |
| **State** | open |
| **Labels** | `solvers.dsolve`, `solvers.dsolve.system` |
| **Opened** | 2017-03-09 |
| **Updated** | 2020-03-11 |

## Body

I have fixed many of the problems with systems in ODE.py.  See the attached notebook (its Python 3 -- huge native Jordan exp takes several pages -- useful info but definitely skip ahead): 

But I need advice, guidance, help, ...   before I start generating pull requests, which I also am not very good at.   Here are my initial thoughts. 

a) I'm concerned about speed.  In particular, I'm using **integrate** very naively and any help on how to do sympy integrals better and faster  would be welcome.  I have a "look-up" table approach in mind, but it will be labor intensive (good student project) and may not overcome issues in all cases (???). 

b) Some of the "fixes" not only repair issues, but also would require significant change.  For example, I never could get the **is_complex__** etcetera approach to work for all cases, so I modified the Jordan Block code to return essentially the same thing (complex eigs ==> sines/cosines ).  Also, it works for all linear systems, but some of the special types produce errors or different "looking" solutions, and it should be at the discretion of you all as to when my systems code is called.  

c)  Aaron sent me some initial feedback and referenced issues  #9235, #11718.  I'm not sure what to do about them -- i.e., would I need pull requests addressing those pulls, or just one massive "rewrite" 


Finally, I have developed my own tests (see notebook) as this is part of a larger project on splitting and composition methods for symplectic integrators.   Not sure if you would want other parts of this larger project -- either as a standalone or in connection with ode.py (see end of notebook _dsolveSystem).  

I will contribute one part of the project -- inverse Laplace Transforms -- if they are still needed once I finish developing them.     

Thanks and looking forward to your suggestions. 

Jeff
[ODEPyLinSys3.zip](https://github.com/sympy/sympy/files/831876/ODEPyLinSys3.zip)
[ODEPyLinSys3.pdf](https://github.com/sympy/sympy/files/831875/ODEPyLinSys3.pdf)







