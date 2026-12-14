# 25065: multiset_partition cannot handle multiset as input

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#25065](https://github.com/sympy/sympy/issues/25065) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2023-04-18 |
| **Updated** | 2023-04-19 |

## Body

Consider that the code:

`[p for p in multiset_partitions([1, 1, 1, 2], 2)]
`
produces
`[[[1, 1, 1], [2]], [[1, 1, 2], [1]], [[1, 1], [1, 2]]]
`

where as the code:
```
ms = multiset([1, 1, 1, 2])
print(ms)
[p for p in multiset_partitions(ms, 2)]
```

produces
```
{1: 3, 2: 1}
[[[1], [2]]]
```

Whilst the documentation arguably does make this clear, as it does state ``Return unique partitions of the given multiset (in list form).``, the fact that the argument in the documentation is called `multiset` and the function is called `multiset_partition`, a user could easily be misled into thinking that the function can handle partitioning when supplied when a `multiset`-type argument (which can be found in the same library).

Suggested fixes include changing the documentation of the argument, or (my preference) enabling `multiset`-type arguments for `multiset_partition`.
