# 24679: sympy linsolve

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#24679](https://github.com/sympy/sympy/issues/24679) |
| **State** | open |
| **Labels** | `Performance`, `matrices`, `solvers`, `solvers.linsolve` |
| **Opened** | 2023-02-07 |
| **Updated** | 2023-03-22 |

## Body

I play around with sympy.physics.mechanics quite a bit. Every so often, I need to solve systems of linear equations.
I used _sympy.linsolve_ and _sympy.solve_ to do this, until I learned, from a lecture of Jason Moore, how to do this with _ULsolve_.

1. I never found much difference between solve und linsolve, except I find the output of solve (a dictionary) more practical.
2. It seems, that the ULsolve method is **MUCH** faster than linsolve (or solve), once the system gets a bit larger.

I wonder, why there is such a difference between _ULsolve_ and _linsolve_ - after all, are they not doing the same thing?

My little code attached shows, that ULsolve is a few hundred times faster than linsolve, for N > 2, linsolve seems to become impractical in my code.

The code also shows, that while the solutions are the same within numerical errors, linsolve solutions have **many** more operations.

Of course, linsolve is 'optically' nicer that ULsolve, so I think, it would be nice it it had the same performance (and maybe a nicer output, a dictionary like solve)

Thanks!

```

.. code:: ipython3

    import sympy as sm
    import random
    import time
    
    
    random.seed(105)
    
    N = 2     # dimension of the problem
    
    q_list = [sm.symbols('q' + str(i)) for i in range(N)]     # variables to be solved for
    param_list = [sm.symbols('a' + str(i)) for i in range(5)] # list of parameters, '5' is arbitary
    pL_vals    = [i for i in range(5)]
    
    # set up arbitrary linear equations
    gleichung = []
    for _ in range(N):                 # number of equations
        summe1 = 0
        for q in q_list:
            summe = random.choice(param_list)
            for _ in range(len(param_list)):
                wert = random.choice(param_list)
                c1 = random.choice(param_list)
                c2 = random.choice([sm.sin(c1), sm.cos(c1), sm.exp(c1)])
                summe += wert * c2
            summe1 += summe * q + random.choice(param_list)
        gleichung.append(summe1)
    
    # convert the list to an sm.Matrix, so operation may be done
    equation = sm.Matrix(gleichung) # equation = 0 to be solved for q_list
    # lambdification to check the accuracy of the solutions later
    equation_lam = sm.lambdify(q_list + param_list, equation, cse=True) 
    
    # LU decomposition
    start = time.time()
    matrix_A = equation.jacobian(q_list)
    vector_b = equation.subs({i: 0 for i in q_list})
    solution = matrix_A.LUsolve(-vector_b)
    print('it took {:.5f} sec to solve with LU.solve'.format(time.time() - start))
    
    op_zahl = sum([solution[l].count_ops(visual=False) for l in range(N)])
    print('solution contains {} operations'.format(op_zahl))
    
    solution_lam = sm.lambdify(param_list, solution, cse=True )
    loesung = [solution_lam(*pL_vals)[i][0] for i in range(N)]
    print('the solution with ULsolve is:', loesung)
    print('The closer these values are to zero, the better the solution', equation_lam(*loesung, *pL_vals),'\n')
    
    
    # using sm.linsolve
    if N < 3:
        start = time.time() 
        solution, = sm.linsolve(equation, q_list)
        print('it took {:.5f} sec to solve with sm.linsolve'.format(time.time() - start))
        
        op_zahl = sum([solution[l].count_ops(visual=False) for l in range(N)])
        print('solution contains {} operations'.format(op_zahl))
           
        solution_lam = sm.lambdify(param_list, solution, cse=True)
        loesung = [solution_lam(*pL_vals)[i] for i in range(N)]
        print('the solution with linsolve is:', loesung, '\n')
    
        
    # using sm.solve
    if N < 3:
        start = time.time() 
        solution = sm.solve(equation, q_list)
        print('it took {:.5f} sec to solve with sm.solve'.format(time.time() - start))
        
        op_zahl = sum([solution[l].count_ops(visual=False) for l in q_list])
        print('solution contains {} operations'.format(op_zahl))
        
        solution = [solution[i] for i in q_list]
        solution_lam = sm.lambdify(param_list, solution, cse=True)
        loesung = solution_lam(*pL_vals)
        print('the solution with sm.sove is:', loesung)

```
