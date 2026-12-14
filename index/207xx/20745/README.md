# 20745: Undocumented Behavior of is_decreasing, is_increasing, is_strictly_decreasing, is_strictly_increasing, and is_subset

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#20745](https://github.com/sympy/sympy/issues/20745) |
| **State** | open |
| **Labels** | `calculus`, `sets` |
| **Opened** | 2021-01-05 |
| **Updated** | 2021-02-15 |

## Body

Hello.
I have noticed some undocumented behavior of these functions:

1. sympy.calculus.singularities.is_decreasing ([link to docs](https://docs.sympy.org/latest/modules/calculus/index.html#sympy.calculus.singularities.is_decreasing))
2. sympy.calculus.singularities.is_increasing ([link to docs](https://docs.sympy.org/latest/modules/calculus/index.html#sympy.calculus.singularities.is_increasing)) 
3. sympy.calculus.singularities.is_strictly_decreasing ([link to docs](https://docs.sympy.org/latest/modules/calculus/index.html#sympy.calculus.singularities.is_strictly_decreasing))
4. sympy.calculus.singularities.is_strictly_increasing ([link to docs](https://docs.sympy.org/latest/modules/calculus/index.html#sympy.calculus.singularities.is_strictly_increasing))
5. sets.Set.is_subset ([link to docs](https://docs.sympy.org/latest/modules/sets.html#sympy.sets.sets.Set.is_subset))

All these methods declared to return either `True` or `False` as their result. However, these return `None` in some circumstances. 
My example: 
```python
x = sympy.Symbol('x')
f = sympy.exp(sympy.sin(x))
intervals = [Interval.open(0, Pi/2), Interval.open(Pi/2, 3*Pi/2), Interval.open(3*Pi/2, 2*Pi)]
for interval in intervals:
    display(interval)
    print(is_monotonic(f, interval=interval, symbol=x), 
            is_decreasing(f, interval=interval, symbol=x), is_increasing(f, interval=interval, symbol=x),
            is_strictly_decreasing(f, interval=interval, symbol=x), is_strictly_increasing(f, interval=interval, symbol=x))
```
Result of the code execution are:
![image](https://user-images.githubusercontent.com/64870515/103652746-9d5f4800-4f74-11eb-9558-79df5ad82ea8.png)
The function (red) and its derivative (purple) with the points of interest ([link to desmos for interactive view](https://www.desmos.com/calculator/taegfbqemn)):
![image](https://user-images.githubusercontent.com/64870515/103652870-c7186f00-4f74-11eb-867c-66fb28b206f1.png)

The source of the functions can be found [here](https://github.com/sympy/sympy/blob/master/sympy/calculus/singularities.py).
Let me reproduce the actual code that runs (for instance, in case of the interval (0, Pi/2) and when checking for increase):
```python
x = sympy.Symbol('x')
f = sympy.exp(sympy.sin(x))
df = f.diff()
sol = sympy.solveset((lambda x: x>=0)(df), x, S.Reals)
print(Interval.open(0, Pi/2).is_subset(sol))
``` 
This code prints None, so does the sympy.calculus.singularities.is_increasing. 
The reasons is `is_subset`. Maybe it behaves in such a way because `sol` is a ConditionSet: 
![image](https://user-images.githubusercontent.com/64870515/103653512-ae5c8900-4f75-11eb-8a86-fc9f76e68613.png)

I do not know if it is a bug or just undocumented behavior, but in my opinion functions should not return `None`. If the software cannot tell you the answer, it'd better raise an exception, not just return `None`.
