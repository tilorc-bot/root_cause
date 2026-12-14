# 5264: Pow.is_bounded could handle more cases

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#5264](https://github.com/sympy/sympy/issues/5264) |
| **State** | open |
| **Labels** | `Bug`, `assumptions`, `imported` |
| **Opened** | 2011-01-26 |
| **Updated** | 2021-11-19 |

## Body

The request for whether a power is bounded or not could give a definitive answer in more cases. The commit 2164 in branch 2084 gives different answers than master in these cases:

```
KEY:
  eps = infinitesimal=True
  ~eps= infinitesimal=False
  x   = generic symbol
  n_  = negative=True
  nn_ = nonnegative=True

               s base**exponent bounded?
               -------------------------
                    master
base      exponent    |   2164
 |         |          |   |
-2        -oo       None True 
-2        -2        None True 
-2        n_eps     None True 
-2        n_~eps    None True 
-2        n_x       None True 
0         oo        None True 
0         nn_eps    None True 
0         nn_~eps   None True 
0         nn_x      None True 
2         -oo       None True 
2         -2        None True 
2         n_eps     None True 
2         n_~eps    None True 
2         n_x       None True 
eps       0         None True 
eps       2         None True 
n_eps     0         None True 
n_eps     2         None True 
n_x       -oo       None True 
n_x       -2         None True 
n_x       n_eps     None True 
n_x       n_~eps    None True 
n_x       n_x       None True 
nn_eps    0         None True 
nn_eps    2         None True 
n_~eps  -oo         None True 
n_~eps  -2          None True 
n_~eps  n_eps       None True 
n_~eps  n_~eps      None True 
n_~eps  n_x         None True 
nn_~eps -oo         None True 
nn_~eps -2          None True 
nn_~eps n_eps       None True 
nn_~eps n_~eps      None True 
nn_~eps n_x         None True 

Note: although actual values above would not result in a power (like 0**oo) concrete values were used rather than generating many different symbols. These base and exponent values were then fed into a routine to simulate the logic of master's power's is_bounded routine.

Does anyone see logic errors here?
```

Original issue for #5264: http://code.google.com/p/sympy/issues/detail?id=2165
Original author: https://code.google.com/u/117933771799683895267/
Original owner: https://code.google.com/u/117933771799683895267/

