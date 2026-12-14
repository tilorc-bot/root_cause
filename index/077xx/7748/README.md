# 7748: Implement fast pattern matching/replacement for ~10,000 rules

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#7748](https://github.com/sympy/sympy/issues/7748) |
| **State** | open |
| **Labels** | `integrals` |
| **Opened** | 2014-07-18 |
| **Updated** | 2014-09-17 |

## Body

SymPy has pattern matching and replacement allowing to find and substitute things, using a rule like:

```
log(x*y) -> log(x) + log(y)
```

What we need now is to make this work for very large list of such rules, on the order of 10,000. A naive implementation would try each rule from this list until it matches, which will be very slow.

The way to do that fast is to construct a decision tree from these rules, based on the structure of the expression tree (e.g. `Pow(Mul(2, Add(x, y)), 4)`): you look at the root of the tree (`Pow`), and create a list of rules that have `Pow` there, another for `Mul`, `Add`, and so on. Then recursively for each node, so in the `Pow` branch, the two nodes are `Mul` and `Integer` in our example, but the tree would have all options for `base` and all options for `exp`. Then when a given expression is being matched, one just quickly descents this decision tree based on the types of the nodes. This will be very quick. At the end, you obtain a list of rules, that match.

Depending on the application, when constructing this tree, one can decide what to do if two or more rules match the given expression (i.e. two or more rules are at a leaf of the tree). For example, the new rule can overwrite the old rule, or an exception can be raised, or all such rules will be returned.

In addition, typically there are conditions under which a given rule can be applied. For example for the rule above:

```
log(x*y) -> log(x) + log(y);   x > 0, y > 0
```

We need to implement those too. One way to implement those is to simply attach the conditions to each rule, then the decision rule will return all rules that match (no matter what conditions) and then one just quickly checks which conditions apply (possibly again with some decision tree, if we have lots of those). Finally, once the given rule is found, the replacement is done. The conditions are typically more complicated, e.g. `4*b*c-a > 0` or `a/b > 0`.

Conclusion: implement it in a way, so that we have a system, where one can enter ~10,000 replacement rules with conditions, and it will quickly find the given rule + conditions, apply the replacement, or tells us that no rule was found (or that it didn't match conditions). One obvious application is #7749, but this should be implemented in a way so that it could be used for other applications as well, like ODEs.

