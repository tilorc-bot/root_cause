# 22599: Dominance order between integer partitions

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#22599](https://github.com/sympy/sympy/issues/22599) |
| **State** | open |
| **Labels** | `ntheory` |
| **Opened** | 2021-12-04 |
| **Updated** | 2025-11-03 |

## Body

Hello,

  It would be nice to have the dominance order between integer partitions. Here is a possible implementation:

```python
def to_array(self):
    d = self.as_dict()
    if len(d) == 0:
        return np.asarray([], dtype=int)
    return np.repeat(list(d.keys()), list(d.values()))

def is_dominated_by(self, kappa):
    kappa_array = kappa.to_array()
    n = np.sum(kappa_array)
    kappa_array = np.concatenate((kappa_array, np.repeat(0, n - len(kappa_array))))
    self_array = self.to_array()
    for i in range(len(self_array)):
        if np.sum(self_array[:(i+1)]) > np.sum(kappa_array[:(i+1)]):
            return False
    return True

def dominates(self, kappa):
    return kappa.is_dominated_by(self)
```
