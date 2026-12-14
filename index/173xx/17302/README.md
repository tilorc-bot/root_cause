# 17302: [Discussion]: Class for Truss analysis in continuum_mechanics

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#17302](https://github.com/sympy/sympy/issues/17302) |
| **State** | open |
| **Labels** | `physics.continuum_mechanics` |
| **Opened** | 2019-07-31 |
| **Updated** | 2020-04-10 |

## Body

This is a discussion prior to starting the implementation of a class `Truss`, which helps in solving for the reactions in a loaded Truss.
This is the API that I had initially thought of :
```
>>> t = Truss()
>>> t.add_node("node_1", x_position, y_position)  # makes a dict- {'node_1': (x, y)}
>>> t.add_member(start_node, end_node)
>>> t.apply_load(node_1, magnitude=10, dir='x') # only point loads
>>> t.apply_moment(node_3, magnitude, dir='z')
>>> t.apply_support(node_4, type="fixed")
>>> t.solve()     # solve for reaction and internal forces
>>> t.reactions
# returns a dict with the values of reactions
```
This API considers `Truss` to be a mutable class. But I am not sure whether we want a mutable or a non-mutable class for it. We could probably have a discussion on it.
Further details about solving for the reaction can be seen from phase-IV of the proposal [here](https://docs.google.com/document/d/1LOtMTr9cCrzQ8_OnKrgkZs8wFS9N9PxlR10h3aKG0jg/edit?usp=sharing)
It is based on the idea described [here](http://www.bennettlovelady.net/2013/09/analysing-a-truss-with-numpy-part-1/)

ping @jashan498 @moorepants @oscarbenjamin 
