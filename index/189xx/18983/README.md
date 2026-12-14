# 18983: [Discussion] Rename Category to FiniteCategory, and add a Category class that allows infinite ones

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#18983](https://github.com/sympy/sympy/issues/18983) |
| **State** | open |
| **Labels** | `Enhancement`, `categories` |
| **Opened** | 2020-03-28 |
| **Updated** | 2020-05-08 |

## Body

Hi,
From what I understood in the categories module, the ``Category`` class allows only finitely many objects, hence a finite category. However, the standard and most important categories such as the Category of Sets, Category of Monoids, Category of Vector Spaces, etc. are infinite. And I propose to implement these as a part of GSoC 2020 (I'll put up the formal proposal soon). But to implement any of these I will definitely need some sort of a base class, that represents abstract infinite categories. How should I go about implementing that?
In order to define an abstract category `C`, we need the following data:

- objects `a`, `b`, . . . ,

- for any two objects `a` and `b`, a set of morphisms
`C(a, b)`

- for each object `a`, a distinguished element
of `C(a, a)` denoted `id_a` .

- a composition rule `*` for morphisms, that is associative and unital

One way of implementing it, could be defining symbolically what the objects of a category are, its morphisms, id's etc. What I mean is something like:
```
class AbstractCategory(Basic):
    objects_type = None
    morphisms_type = None
    composition_rule = None
    pass #various util functions such as _contains will also be defined in this class

class CategoryOfSets(AbstractCategory):
    objects_type = Set
    morphisms_type = Function
    composition_rule = CompositeFunction
```
But there are a few problems in my approach:

- I couldn't find any suitable symbolic class to represent **set-theoretic functions**, i.e., functions that are aware of their domain and codomain (I looked at the `Function` class, but it didn't seem like one can specify domain and codomain). If there is a suitable class, please let me know, it would be a big help.

- This way, only the super-categories can be implemented, i.e., I don't see a direct way to derive something like `CategoryOfFiniteSets` from `CategoryOfSets`.

Suggestions/ideas/views are greatly appreciated.
Also, respected mentors, could you please tell me if this, in its entirety, would make a valid project for GSoC 2020? 

