# 23828: `div` result depends (in a non-obvious way) on symbols in expression

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#23828](https://github.com/sympy/sympy/issues/23828) |
| **State** | open |
| **Labels** | `Documentation`, `polys` |
| **Opened** | 2022-07-25 |
| **Updated** | 2022-07-26 |

## Body

I haven't looked into the code but does this make sense?
```python
>>> for qq in var('c:z'):
...     print(qq,len([i for i in var('a:z') if div(a*i + b + qq, a)[0] != 0]))
c 26
d 26
e 26
f 26
g 26
h 26
i 26
j 26
k 26
l 26
m 26
n 26
o 26
p 3
q 4
r 5
s 6
t 7
u 8
v 9
w 10
x 0
y 1
z 2
```
For example,
```python
>>> div(a*x + b + p, a)  # and similar for y or z instead of x
(x, b + p)
>>> div(a*v + b + p, a)
(0, a*v + b + p)
```
