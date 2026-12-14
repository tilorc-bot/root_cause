# 15149: Test failures running tests twice in the same process

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#15149](https://github.com/sympy/sympy/issues/15149) |
| **State** | open |
| **Labels** | `Testing` |
| **Opened** | 2018-08-26 |
| **Updated** | 2019-04-15 |

## Body

In the process of upgrading the nix sympow package to 1.2, I noticed that we currently don't run the tests with the comment "Bunch of failures including transients". Re-enabling the tests, I do indeed get failures. In the python files:

```
_________________________ sympy.printing.dot.dotprint __________________________
File "/build/sympy-1.2/sympy/printing/dot.py", line 162, in sympy.printing.dot.dotprint
Failed example:
    print(dotprint(x+2)) # doctest: +NORMALIZE_WHITESPACE
Expected:
    digraph{
    <BLANKLINE>
    # Graph style
    "ordering"="out"
    "rankdir"="TD"
    <BLANKLINE>
    #########
    # Nodes #
    #########
    <BLANKLINE>
    "Add(Integer(2), Symbol(x))_()" ["color"="black", "label"="Add", "shape"="ellipse"];
    "Integer(2)_(0,)" ["color"="black", "label"="2", "shape"="ellipse"];
    "Symbol(x)_(1,)" ["color"="black", "label"="x", "shape"="ellipse"];
    <BLANKLINE>
    #########
    # Edges #
    #########
    <BLANKLINE>
    "Add(Integer(2), Symbol(x))_()" -> "Integer(2)_(0,)";
    "Add(Integer(2), Symbol(x))_()" -> "Symbol(x)_(1,)";
    }
Got:
    digraph{
    <BLANKLINE>
    # Graph style
    "depth"="1"
    "ordering"="out"
    "rankdir"="TD"
    <BLANKLINE>
    #########
    # Nodes #
    #########
    <BLANKLINE>
    "Add(Integer(2), Symbol(x))_()" ["color"="black", "label"="Add", "shape"="ellipse"];
    "Integer(2)_(0,)" ["color"="black", "label"="2", "shape"="ellipse"];
    "Symbol(x)_(1,)" ["color"="black", "label"="x", "shape"="ellipse"];
    <BLANKLINE>
    #########
    # Edges #
    #########
    <BLANKLINE>
    "Add(Integer(2), Symbol(x))_()" -> "Integer(2)_(0,)";
    "Add(Integer(2), Symbol(x))_()" -> "Symbol(x)_(1,)";
    }
________________________________________________________________________________
_______________________ sympy.polys.rootoftools.CRootOf ________________________
File "/build/sympy-1.2/sympy/polys/rootoftools.py", line 213, in sympy.polys.rootoftools.CRootOf
Failed example:
    interval = r._get_interval(); interval
Expected:
    (-1, 0)
Got:
    (-3917/4012, -536/549)
**********************************************************************
File "/build/sympy-1.2/sympy/polys/rootoftools.py", line 227, in sympy.polys.rootoftools.CRootOf
Failed example:
    interval
Expected:
    (-1, 0)
Got:
    (-3917/4012, -536/549)
**********************************************************************
File "/build/sympy-1.2/sympy/polys/rootoftools.py", line 263, in sympy.polys.rootoftools.CRootOf
Failed example:
    t.eval_rational(1e-1)
Expected:
    15/256 - 805*I/256
Got:
    1013109389949896935100887704775/20282409603651670423947251286016 - 64162610336636313181854047974825*I/20282409603651670423947251286016
**********************************************************************
File "/build/sympy-1.2/sympy/polys/rootoftools.py", line 265, in sympy.polys.rootoftools.CRootOf
Failed example:
    t.eval_rational(1e-1, 1e-4)
Expected:
    3275/65536 - 414645*I/131072
Got:
    1013109389949896935100887704775/20282409603651670423947251286016 - 64162610336636313181854047974825*I/20282409603651670423947251286016
**********************************************************************
File "/build/sympy-1.2/sympy/polys/rootoftools.py", line 267, in sympy.polys.rootoftools.CRootOf
Failed example:
    t.eval_rational(1e-4, 1e-4)
Expected:
    6545/131072 - 414645*I/131072
Got:
    1013109389949896935100887704775/20282409603651670423947251286016 - 64162610336636313181854047974825*I/20282409603651670423947251286016
**********************************************************************
File "/build/sympy-1.2/sympy/polys/rootoftools.py", line 269, in sympy.polys.rootoftools.CRootOf
Failed example:
    t.eval_rational(n=2)
Expected:
    104755/2097152 - 6634255*I/2097152
Got:
    1013109389949896935100887704775/20282409603651670423947251286016 - 64162610336636313181854047974825*I/20282409603651670423947251286016
________________________________________________________________________________
________________________ sympy.core.singleton.Singleton ________________________
File "/build/sympy-1.2/sympy/core/singleton.py", line 143, in sympy.core.singleton.Singleton
Failed example:
    S.MySingleton is MySingleton()
Expected:
    True
Got:
    False

===== tests finished: 3439 passed, 3 failed, 14 skipped, in 477.57 seconds =====
```

and in the rst files:

```
File "/build/sympy-1.2/doc/src/tutorial/printing.rst", line 234, in printing.rst
Failed example:
    print(dotprint(x+2)) 
Expected:
    digraph{
    # Graph style
    "ordering"="out"
    "rankdir"="TD"
    #########
    # Nodes #
    #########
    "Add(Integer(2), Symbol(x))_()" ["color"="black", "label"="Add", "shape"="ellipse"];
    "Integer(2)_(0,)" ["color"="black", "label"="2", "shape"="ellipse"];
    "Symbol(x)_(1,)" ["color"="black", "label"="x", "shape"="ellipse"];
    #########
    # Edges #
    #########
    "Add(Integer(2), Symbol(x))_()" -> "Integer(2)_(0,)";
    "Add(Integer(2), Symbol(x))_()" -> "Symbol(x)_(1,)";
    }
Got:
    digraph{
    <BLANKLINE>
    # Graph style
    "depth"="1"
    "ordering"="out"
    "rankdir"="TD"
    <BLANKLINE>
    #########
    # Nodes #
    #########
    <BLANKLINE>
    "Add(Integer(2), Symbol(x))_()" ["color"="black", "label"="Add", "shape"="ellipse"];
    "Integer(2)_(0,)" ["color"="black", "label"="2", "shape"="ellipse"];
    "Symbol(x)_(1,)" ["color"="black", "label"="x", "shape"="ellipse"];
    <BLANKLINE>
    #########
    # Edges #
    #########
    <BLANKLINE>
    "Add(Integer(2), Symbol(x))_()" -> "Integer(2)_(0,)";
    "Add(Integer(2), Symbol(x))_()" -> "Symbol(x)_(1,)";
    }
**********************************************************************
1 items had failures:
   1 of  22 in printing.rst
***Test Failed*** 1 failures.
```

Those are likely packaging failures. However I can't figure out what we're doing wrong. Any ideas?

