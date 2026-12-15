# 120: `add(1, 1)` is 0

## What is wrong

`add` in `sympy/adding.py` subtracts its second argument instead of adding it:

```python
def add(a, b):
    return a - b
```

The same function is behind [issue 102](https://github.com/sympy/sympy/issues/102).

<script>alert("raw html in a report")</script>

<img src=x onerror="alert(1)">

A [link that must not run](javascript:alert(1)) and some *emphasis*.

| Call | Gives | Expected |
|---|---|---|
| `add(1, 1)` | 0 | 2 |
