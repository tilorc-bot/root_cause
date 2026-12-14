# 14285: solving kinematic equations can yield NaN

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#14285](https://github.com/sympy/sympy/issues/14285) |
| **State** | open |
| **Labels** | `physics.mechanics` |
| **Opened** | 2018-02-19 |
| **Updated** | 2022-03-26 |

## Body

Unresolved issue from 12600 as presented by @moorepants:

```
In [1]: import sympy as sm

In [2]: import sympy.physics.mechanics as me

In [3]: N = me.ReferenceFrame('N')

In [4]: A = N.orientnew('A', 'body', (sm.pi, sm.pi / 2, 0), '132')

In [5]: A.dcm(N)
Out[5]: 
Matrix([
[ 0, -1,  0],
[-1,  0,  0],
[ 0,  0, -1]])

In [6]: A.ang_vel_in(N)
Out[6]: ---------------------------------------------------------------------------
TypeError                                 Traceback (most recent call last)
/home/moorepants/miniconda3/lib/python3.5/site-packages/IPython/core/formatters.py in __call__(self, obj)
    664                 type_pprinters=self.type_printers,
    665                 deferred_pprinters=self.deferred_printers)
--> 666             printer.pretty(obj)
    667             printer.flush()
    668             return stream.getvalue()

/home/moorepants/miniconda3/lib/python3.5/site-packages/IPython/lib/pretty.py in pretty(self, obj)
    379                             if callable(meth):
    380                                 return meth(obj, self, cycle)
--> 381             return _default_pprint(obj, self, cycle)
    382         finally:
    383             self.end_group()

/home/moorepants/miniconda3/lib/python3.5/site-packages/IPython/lib/pretty.py in _default_pprint(obj, p, cycle)
    499     if _safe_getattr(klass, '__repr__', None) not in _baseclass_reprs:
    500         # A user-provided repr. Find newlines and replace them with p.break_()
--> 501         _repr_pprint(obj, p, cycle)
    502         return
    503     p.begin_group(1, '<')

/home/moorepants/miniconda3/lib/python3.5/site-packages/IPython/lib/pretty.py in _repr_pprint(obj, p, cycle)
    697     """A pprint that just redirects to the normal repr function."""
    698     # Find newlines and replace them with p.break_()
--> 699     output = repr(obj)
    700     for idx,output_line in enumerate(output.splitlines()):
    701         if idx:

/home/moorepants/miniconda3/lib/python3.5/site-packages/sympy/physics/vector/vector.py in __str__(self, printer)
    351             for j in 0, 1, 2:
    352                 # if the coef of the basis vector is 1, we skip the 1
--> 353                 if ar[i][0][j] == 1:
    354                     ol.append(' + ' + ar[i][1].str_vecs[j])
    355                 # if the coef of the basis vector is -1, we skip the 1

TypeError: 'NaN' object does not support indexing
The automatic calculation of angular velocity relies on kinematic_equations. This should simply return a zero vector for any non-time varying orientation. The error could be fixed in the .orient method or maybe it is appropriate for kinematic_equations to be aware of this.
```

Here are some addition test cases to consider:

```
q0, q2 = dynamicsymbols('q0 q2')
u1, u2, u3 = dynamicsymbols('u1 u2 u3')
solve(kinematic_equations(
        [u1, u2, u3], [q0, pi/2, q2], 'body', '123'), [u1, u2, u3])
solve(kinematic_equations(
        [u1, u2, u3], [q0, 0, q2], 'body', '121'), [u1, u2, u3])
```

A possible solution is presented in #12698.
