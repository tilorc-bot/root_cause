# 9815: Implement representation for arbitrarily indexed Unions and Intersections 

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#9815](https://github.com/sympy/sympy/issues/9815) |
| **State** | open |
| **Labels** | `sets` |
| **Opened** | 2015-08-12 |
| **Updated** | 2018-03-18 |

## Body

At present SymPy cannot represent arbitrarily index Unions and intersection. In symbolic notation we need ![union](http://quicklatex.com/cache3/34/ql_32bcb1c766c59cfacf8c1ae865045534_l3.png) and ![intersection](http://quicklatex.com/cache3/01/ql_7fd273d7d061055326621fd5d4d44901_l3.png) where ![alpha](http://quicklatex.com/cache3/63/ql_1b9327312b7a89e41390c82ab91a2963_l3.png) is the indexing variable, ![I](http://quicklatex.com/cache3/d2/ql_6c9c97eaa68c70fa6daa0659890b4cd2_l3.png) is the index set and ![X_alpha](http://quicklatex.com/cache3/f5/ql_a92029191aa0a7458c3c785473de65f5_l3.png) forms a collection of sets indexed by ![alpha](http://quicklatex.com/cache3/63/ql_1b9327312b7a89e41390c82ab91a2963_l3.png).

If we allow a Set objects as input to union, then the above Union can be represented by, Intersections can be represented similarly.

``` python
Union(ImageSet(Lambda(a, X(a)), I)
```

