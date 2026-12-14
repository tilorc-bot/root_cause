# 15387: Explicit Sum compatibility for tensor.index_methods

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#15387](https://github.com/sympy/sympy/issues/15387) |
| **State** | open |
| **Labels** | `concrete`, `tensor` |
| **Opened** | 2018-10-13 |
| **Updated** | 2019-01-30 |

## Body

I'd like to make a PR adding explicit `Sum` compatibility to the tensor  module's index_methods `get_contraction_structure` and `get_indices`. I haven't found a discussion about how we would like this to work, so let me start one here. These are my desires for this:

## Backwards Compatibility
Explicit sums over contracted indices should give the same result as the implicit sum. Example:
```python
>>> n = symbols('n', integer=True)
>>> x, y = symbols('x, y', cls=IndexedBase)
>>> i = Idx('i', n)
>>> j = Idx('j', n)
>>> z = x[i, j] * y[j]
>>> get_indices(z)
({i}, {})
>>> get_contraction_structure(z)
{(j,): {x[i, j]*y[j]}}
>>> z = Sum(z, j)
>>> get_indices(z)
({i}, {})
>>> get_contraction_structure(z)
{(j,): {x[i, j]*y[j]}}
```
This last output is a point of debate, since we could also say `{(j,): {Sum(x[i, j]*y[j], j)}}` instead. I think the former looks nicer and contains the same information, but the latter is perhaps more consistent. Let's look at a nested structure involving sums. My proposal would be:
*implicit*
```python
>>> z = (x[i, j] * y[j] + y[i]) * y[i] 
>>> get_indices(z)
(set(), {})
>>> get_contraction_structure(z)
{
    (i,): {(x[i, j]*y[j] + y[i])*y[i]}, 
    (x[i, j]*y[j] + y[i])*y[i]: [
        {(j,): {x[i, j]*y[j]}, None: {y[i]}}
    ]
}
```
*explicit*
```python
>>> z = Sum((Sum(x[i, j] * y[j], j) + y[i]) * y[i], i)
>>> get_indices(z)
(set(), {})
>>> get_contraction_structure(z)
{
    (i,): {(Sum(x[i, j] * y[j], j) + y[i])*y[i]}, 
    (Sum(x[i, j] * y[j], j) + y[i])*y[i]: [
        {(j,): {x[i, j] * y[j]}, None: {y[i]}}
    ]
}
```
This way the explicit sums are as invisible as possible, without removing them from the expression used as a key. (`(Sum(x[i, j] * y[j], j) + y[i])*y[i]`) I think this inner sum over `j` should stay explicitly written as it is here, but the outer sum over `i` can be safely ignored.

## Summed over `Idx` become contracted

Explicitly summing over an `Idx` makes it contracted. For example, in
```python
>>> z = x[i] * x[i]
>>> get_indices(z)
({i}, {})
>>> get_contraction_structure(z)
{None: {x[i]**2}}
```
`i` is not considered contracted. However, what if I want to represent a dot product (x^T).x?
```python
>>> z = Sum(x[i] * x[i], i)
>>> get_indices(z)
(set(), {})
>>> get_contraction_structure(z)
{(i,): {x[i]**2}}
```
This also allows you to contract indices which could not otherwise be contracted, e.g.
```python
>>> z = Sum(x[i], i)
>>> get_indices(z)
(set(), {})
>>> get_contraction_structure(z)
{(i,): {x[i]}}
```
Summing over `i` here means that it is no longer a free index in this expression.

## Behavior when sums are not this clear

The two cases above are fairly unambiguous, because the user sums over the whole range of the `Idx` object. There are two other scenarios I can think of: summing over only part of the range of the `Idx`, and a sum which is unrelated to the indices.
- In the following example I sum over only part of the range:
```python
>>> n = symbols('n', integer=True)
>>> x, y = symbols('x, y', cls=IndexedBase)
>>> i = Idx('i', range=10)
>>> j = Idx('j', range=10)
>>> z = Sum(x[i, j] * y[j], (j, 0, 5)
```
I'm unsure what should happen here. Either `j` is no longer considered contracted, or perhaps this should just raise some kind of Exception, perhaps an `IndexConformanceException`, so the user can figure it out for themselves.
- I think sums over non-`Idx` should just be ignored, since this discussion does not concern them.

I'm curious to hear what people think about this. After consensus is reached I wouldn't mind making a PR out of this, I already have done some of the work locally.
