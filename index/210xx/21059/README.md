# 21059: Problem with sympy.physics.wigner_3j

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#21059](https://github.com/sympy/sympy/issues/21059) |
| **State** | open |
| **Labels** | `physics.quantum` |
| **Opened** | 2021-03-09 |
| **Updated** | 2021-03-11 |

## Body

wigner_3j appears to give non-zero values for Wigner 3j symbols that have invalid (non-physical) arguments. For example, wigner_3j(0.5,0.0,0.5,0.0,0.0,0.0) evaluates to sqrt(2)/2 when in fact these arguments are invalid (which can be checked here http://dentonwoods.nfshost.com/3j6j9j.html or here http://www-stone.ch.cam.ac.uk/wigner.shtml). Below are some more such examples. 

The documentation asks for the arguments to be integer or half-integer. However, is it up to the user to also check if the arguments are actually physically valid? Shouldn't unphysical arguments such as the ones below trigger an error or evaluate to zero? 

wigner_3j(0.0,0.5,0.5,0.0,0.0,0.0)=sqrt(2)/2
wigner_3j(0.0,1.5,1.5,0.0,0.0,0.0)=-1/2
wigner_3j(0.0,2.5,2.5,0.0,0.0,0.0)=sqrt(6)/6
wigner_3j(0.5,0.0,0.5,0.0,0.0,0.0)=sqrt(2)/2
wigner_3j(0.5,0.5,0.0,0.0,0.0,0.0)=sqrt(2)/2
wigner_3j(0.5,0.5,0.5,0.0,0.0,0.0)=sqrt(2)/2
wigner_3j(0.5,0.5,1.0,0.0,0.0,0.0)=sqrt(6)/6
wigner_3j(0.5,1.0,0.5,0.0,0.0,0.0)=sqrt(6)/6
wigner_3j(0.5,1.0,1.0,0.0,0.0,0.0)=sqrt(6)/6
wigner_3j(0.5,1.0,1.5,0.0,0.0,0.0)=sqrt(3)/6
wigner_3j(0.5,1.5,1.0,0.0,0.0,0.0)=-sqrt(3)/6
wigner_3j(0.5,1.5,1.5,0.0,0.0,0.0)=-sqrt(3)/6
wigner_3j(0.5,1.5,2.0,0.0,0.0,0.0)=-sqrt(5)/5
wigner_3j(0.5,2.0,1.5,0.0,0.0,0.0)=-sqrt(5)/10
wigner_3j(0.5,2.0,2.0,0.0,0.0,0.0)=-sqrt(5)/5
wigner_3j(0.5,2.0,2.5,0.0,0.0,0.0)=-sqrt(30)/30
wigner_3j(0.5,2.5,2.0,0.0,0.0,0.0)=sqrt(30)/15
wigner_3j(0.5,2.5,2.5,0.0,0.0,0.0)=sqrt(30)/30
wigner_3j(1.0,0.5,0.5,0.0,0.0,0.0)=sqrt(6)/6
wigner_3j(1.0,0.5,1.0,0.0,0.0,0.0)=sqrt(6)/6
wigner_3j(1.0,0.5,1.5,0.0,0.0,0.0)=sqrt(3)/6
wigner_3j(1.0,1.0,1.5,0.0,0.0,0.0)=sqrt(6)/12
wigner_3j(1.0,1.5,0.5,0.0,0.0,0.0)=-sqrt(3)/6
wigner_3j(1.0,1.5,2.0,0.0,0.0,0.0)=sqrt(15)/15
wigner_3j(1.0,1.5,2.5,0.0,0.0,0.0)=sqrt(15)/15
wigner_3j(1.0,2.0,1.5,0.0,0.0,0.0)=sqrt(15)/30
wigner_3j(1.0,2.0,2.5,0.0,0.0,0.0)=-sqrt(30)/30
wigner_3j(1.0,2.5,1.5,0.0,0.0,0.0)=sqrt(15)/15

