# 21895: Congruence closure algorithm for proving ground symbolic identities

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#21895](https://github.com/sympy/sympy/issues/21895) |
| **State** | open |
| **Labels** | `unify` |
| **Opened** | 2021-08-19 |
| **Updated** | 2021-08-19 |

## Body

I have a demonstration of a lightweight congruence closure algorithm which can be used to prove the conjectures containing only constant symbols, given a set of identities containing only constant symbols
I defer the explanation to the references below, and I may also need to complete the implementation of this demo to be able to do afterwards

1. A helper function which can convert between expression tree and term graph representation of equational identities
2. Use less naive implementation of common subexpression identification algorithm below

References:
1. Greg Nelson and Derek C. Oppen. 1980. Fast Decision Procedures Based on Congruence Closure. J. ACM 27, 2 (April 1980), 356–364. DOI:https://doi.org/10.1145/322186.322198
2. Baader, F., & Nipkow, T. (1998). Equational Problems. In Term Rewriting and All That (pp. 58-92). Cambridge: Cambridge University Press. doi:10.1017/CBO9781139172752.005

```python3
"""
V - A dictionary with each entries representing ``Vertex index: Vertex label``
E - A dictionary with each entries representing ``Vertex index: Tuple of successor vertex indices``
G - A set of 2-tuples with each entries representing the quantifier-free equational identities

Constant terms need to be encoded as ``Vertex index: Empty tuple`` for each edges
as they are considered as special cases of nullary function application (e.g. f(), g(), a(), ...) in the reference
"""
# Congruence Closure Algorithm
def label(V, u):
    return V[u]


def degree(E, u):
    return len(E[u])


def find(R, u):
    for s in R:
        if u in s:
            return s


def preds(V, E, R, u):
    preds = set()
    for v in V:
        v_succ = E[v]
        if any((equivalent(R, v_succ[i], u) for i in range(degree(E, v)))):
            preds.add(v)
    return preds

        
def equivalent(R, u, v):
    return find(R, u) == find(R, v)


def congruent(V, E, R, p, q):
    if label(V, p) != label(V, q):
        return False
    if degree(E, p) != degree(E, q):
        return False
    p_succ = E[p]
    q_succ = E[q]
    for i in range(degree(E, p)):
        if not equivalent(R, p_succ[i], q_succ[i]):
            return False    
    return True


def union(R, u, v):
    result = set()
    u_class = frozenset()
    v_class = frozenset()
    for s in R:
        if u in s:
            u_class = s
        elif v in s:
            v_class = s
        else:
            result.add(s)
    result.add(u_class.union(v_class))
    return result


def merge(V, E, R, u, v):
    from itertools import product
    
    if equivalent(R, u, v):
        return R
    
    P = preds(V, E, R, u)
    Q = preds(V, E, R, v)
    R = union(R, u, v)
    for p, q in product(P, Q):
        if not equivalent(R, p, q) and congruent(V, E, R, p, q):
            R = merge(V, E, R, p, q)
    return R


def congruence_closure(V, E, R, G):
    for u, v in G:
        R = merge(V, E, R, u, v)
    return R


# Initial Common Subexpression Identification
def initial_identification(V, E):
    from itertools import product
    
    identical_constants = {}
    R = set()
    for v in V:
        if degree(E, v) == 0:
            l = label(V, v)
            if l in identical_constants:
                identical_constants[l].add(v)
            else:
                identical_constants[l] = {v}
        else:
            R.add(frozenset({v}))
            
    for nodes in identical_constants.values():
        R.add(frozenset(nodes))
                
    for nodes in identical_constants.values():
        if len(nodes) == 1:
            continue
        v = nodes.pop()
        R = merge(V, E, R, v, v)
    
    return R


# Printing utilties to help represent each vertex index as actual expressions
def latex_vertex(V, E, u):
    args = [print_vertex(V, E, E[u][i]) for i in range(degree(E, u))]
    args = ", ".join(args)
    return f"{label(V, u)}({args})"


def latex_initial_identities(V, E, G):
    identities = []
    for u, v in G:
        u = print_vertex(V, E, u)
        v = print_vertex(V, E, v)
        identities.append(f'{u} = {v}')
    return " \wedge ".join(identities)


def latex_final_identities(V, E, R):
    identities = []
    for s in R:
        if len(s) == 1:
            continue
        equivalence = [print_vertex(V, E, v) for v in s]
        equivalence = ' = '.join(equivalence)
        identities.append(equivalence)
    return " \wedge ".join(identities)
```

Usage 1:
- Initial Identities: 
  ![image](https://user-images.githubusercontent.com/34944973/129994990-97c6be66-7f47-4f13-89f2-8a706e14d32d.png)
- Final Identities:
  ![image](https://user-images.githubusercontent.com/34944973/129995117-1560921e-8ad6-4a86-9653-d0bab22e54e1.png)

```python
V = {0: 'f', 1: 'f', 2: 'f', 3: 'a'}
E = {0: (1,), 1: (2,), 2: (3,), 3: ()}
G = {(0, 3), (1, 3)}
R = initial_identification(V, E)
R = congruence_closure(V, E, R, G)

print(latex_initial_identities(V, E, G))
print(latex_final_identities(V, E, R))
```

Usage 2:
- Initial Identities: 
  ![image](https://user-images.githubusercontent.com/34944973/129996195-9263d772-b25d-4d94-8203-73be3d836782.png)
- Final Identities:
  ![image](https://user-images.githubusercontent.com/34944973/129996227-fa7e2b33-b681-4b61-ba78-a955d3d8f108.png)

```python
V = {0: 'f', 1: 'f', 2: 'f', 3: 'f', 4: 'f', 5: 'a'}
E = {0: (1,), 1: (2,), 2: (3,), 3: (4,), 4: (5,), 5: ()}
G = {(0, 5), (2, 5)}
R = initial_identification(V, E)
R = congruence_closure(V, E, R, G)

print(latex_initial_identities(V, E, G))
print(latex_final_identities(V, E, R))
```

Usage 3:
- Initial Identities: 
  ![image](https://user-images.githubusercontent.com/34944973/129996303-ec24e58c-2b1a-479d-bc37-b384dd0a7693.png)
- Final Identities:
  ![image](https://user-images.githubusercontent.com/34944973/129996330-e5908459-53bd-45b9-aca7-f306b5ae67a0.png)

```python3
V = {0: 'f', 1: 'f', 2: 'b', 3: 'a', 4: 'b'}
E = {0: (1, 2), 1: (3, 4), 2: (), 3: (), 4: ()}
G = {(1, 3)}
R = initial_identification(V, E)
R = congruence_closure(V, E, R, G)

print(latex_initial_identities(V, E, G))
print(latex_final_identities(V, E, R))
```
