# 29825: Support Lagrange multipliers and Kane's noncontributing forces in MethodBase

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#29825](https://github.com/sympy/sympy/issues/29825) |
| **State** | open |
| **Labels** | `physics.mechanics` |
| **Opened** | 2026-06-03 |
| **Updated** | 2026-06-03 |

## Body

As a follow up to #29815 we should add unifying methods/attributes for exposing and/or manipulating Lagrange multipliers and Kane's auxiliary equations for noncontributing loads.

We should be able to support both things simultaneously for all classes.

Here are some scrap notes from code taken from early commits in #29815 for later reference. The ideas are not fully solidified:

```python
    # KanesMethod: NA
    # LagrangesMethod: (attr) lam_vec
    # JointsMethod: NA
    # System: NA
    # TODO : Add to all methods or only have on Lagrange/TMT?
    # TODO : This is not a great name. Better is lam or lagrange_multipliers or
    # lambda or even l.
    #@property
    #@abstractmethod
    def _lam_vec(self):
        """Column matrix of Lagrange multipliers."""
        pass

    @property
    #@abstractmethod
    def _mass_matrix_aug(self):
        """Returns the mass matrix augmented when Lagrange multipliers and/or
        noncontributing forces are included in the system.

        M in M*[q''] = F
               [lam]

        M in M*[u' ] = F
               [lam]

        """
        """
        [Mk 0  0    0 ][qd ] = [Fk]
        [0  Md Ml.T 0 ][ud ]   [Fd]
        [0  Ml 0    0 ][lam]   [Fl]
        [0  Mu 0    Mf][f  ]   [Ff]

        """
        pass

    @property
    #@abstractmethod
    def _forcing_aug(self):
        """Returns the augmented forcing vector when Lagrange multipliers
        and/or noncontributing forces are included in the system.

        F in M*[q''] = F
               [lam]

        F in M*[u' ] = F
               [lam]
        """
        pass
```
