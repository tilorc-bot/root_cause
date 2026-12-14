# 16120: Use pytest with xdist for multicore tests on Travis

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#16120](https://github.com/sympy/sympy/issues/16120) |
| **State** | open |
| **Labels** | `Testing`, `Travis` |
| **Opened** | 2019-03-01 |
| **Updated** | 2019-03-01 |

## Body

I just discovered that Travis actually runs jobs with 2 cores. The current tests all run in a single process so only using one of those cores.

A quick timing of the ODE module (non-slow) tests shows that:
1. `bin/test sympy/solvers/tests/test_ode.py` takes 347 seconds
2. `pytest sympy/solvers/tests/test_ode.py -m 'not slow'` takes 313 seconds
3. `pytest sympy/solvers/tests/test_ode.py -m 'not slow' -n2` takes 218 seconds

That last example (with `-n2`) is using 2 worker processes although I'm running it on a machine that has 4 cores so really there is one master process and 2 workers. I guess that the timings might not be as good in a genuine 2-core setup.

I don't know how easy it would be to use the `n/m` split feature of `bin/test` with Travis but this suggests that we could replace the 2 current splits with a single run unsing pytest with `-n2`. The result would be a single Travis job that takes 25% longer than the current 2-split job.

Doing the same for the slow tests as well would mean bringing the jobs matrix down from 26 currently to 18 jobs in 3 stages with 1, 2 and 15 jobs per stage. Importantly having 15 jobs in that last stage means that none of those jobs has to wait for another to complete before starting (Travis gives 15 jobs total to SymPy).

There are other advantages in using pytest with Travis since it can produce significantly more useful output for failing tests which is important if you can't reproduce the results locally or are not on a computer set up for local development.
