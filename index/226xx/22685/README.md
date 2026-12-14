# 22685: Regression: Eigenvalue of specific hermitian 4x4 matrix now piecewise instead of actual result

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#22685](https://github.com/sympy/sympy/issues/22685) |
| **State** | open |
| **Labels** | `Performance`, `matrices`, `polys` |
| **Opened** | 2021-12-16 |
| **Updated** | 2021-12-20 |

## Body

Back in sympy 1.5.1 days I ran some calculations where I needed to get the eigenvalues of a hermitian 4x4 matrix.
Now I just tried running the calculations again with sympy 1.9 and they fail miserably.
I have traced back the issue to the eigenvalue calculation of a hermitian 4x4 matrix, which used to simply return a result of type `<class 'sympy.core.add.Add'>` and now is returning `Piecewise`.
I tried to make a simple example, but it turns out that if I make the matrix too simple, then everything actually works.
So here is some example with a simple matrix (which works well) and a more complicated one (which only works in python 1.5.1).
The breakage must have occurred somewhere between 1.5.1 and 1.7.1
It would be great if this could be repaired and/or someone could guide me how I can give recent sympy versions more hints so they can again solve my problems.

    import sympy                                                                                                   
    from sympy import Matrix, I, cos, sin                                                                          
    x, y, z = sympy.symbols('x y z', real=True)                                                                    
    # simple matrix, works well with sympy 1.5.1, 1.7.1 and 1.9                                                    
    H_simple = Matrix([[-0.313*cos(12.64*x) - 0.313*cos(12.64*y) - 0.091*cos(25.43*z) + 0.682, 0, 0.07*sin(12.64*x) + 0.07*I*sin(12.64*y), 0], [0, -0.313*cos(12.64*x) - 0.313*cos(12.64*y) - 0.091*cos(25.43*z) + 0.682, 0, -0.07*sin(12.64*x) + 0.07*I*sin(12.64*y)], [0.07*sin(12.64*x) - 0.07*I*sin(12.64*y), 0, 0.025*cos(12.64*x) + 0.025*cos(12.64*y) + 0.025*cos(25.43*z) - 0.07, 0], [0, -0.07*sin(12.64*x) - 0.07*I*sin(12.64*y), 0, 0.025*cos(12.64*x) + 0.025*cos(12.64*y) + 0.025*cos(25.43*z) - 0.07]])
    ev_simple = H_simple.eigenvals()                                                                               
    ev_simple_list = list(ev_simple.keys())                                                                        
    print(ev_simple_list[0])                                                                                       
    print(type(ev_simple_list[0]))                                                                                 
    print(len(ev_simple_list))                                                                                     
    # complicated matrix, works with 1.5.1, but not 1.7.1 and 1.9                                                  
    H_complicated = Matrix([[-0.313*cos(12.64*x) - 0.313*cos(12.64*y) - 0.091*cos(25.43*z) + 0.682, 0, 0.07*sin(12.64*x) + 0.07*I*sin(12.64*y), 1.0e-20*(-cos(12.64*x) + cos(12.64*y))*sin(25.43*z) - 1.0e-20*I*sin(12.64*x)*sin(12.64*y)*sin(25.43*z)], [0, -0.313*cos(12.64*x) - 0.313*cos(12.64*y) - 0.091*cos(25.43*z) + 0.682, 1.0e-20*(-cos(12.64*x) + cos(12.64*y))*sin(25.43*z) + 1.0e-20*I*sin(12.64*x)*sin(12.64*y)*sin(25.43*z), -0.07*sin(12.64*x) + 0.07*I*sin(12.64*y)], [0.07*sin(12.64*x) - 0.07*I*sin(12.64*y), 1.0e-20*(-cos(12.64*x) + cos(12.64*y))*sin(25.43*z) - 1.0e-20*I*sin(12.64*x)*sin(12.64*y)*sin(25.43*z), 0.025*cos(12.64*x) + 0.025*cos(12.64*y) + 0.025*cos(25.43*z) - 0.07, 0], [1.0e-20*(-cos(12.64*x) + cos(12.64*y))*sin(25.43*z) + 1.0e-20*I*sin(12.64*x)*sin(12.64*y)*sin(25.43*z), -0.07*sin(12.64*x) - 0.07*I*sin(12.64*y), 0, 0.025*cos(12.64*x) + 0.025*cos(12.64*y) + 0.025*cos(25.43*z) - 0.07]])
    ev_complicated = H_complicated.eigenvals()                                                                     
    print(ev_complicated.keys())                                                                                   
    ev_complicated_list = list(ev_complicated.keys())                                                              
    print(ev_complicated_list[0])                                                                                  
    print(type(ev_complicated_list[0]))                                                                            
    print(len(ev_complicated_list))
