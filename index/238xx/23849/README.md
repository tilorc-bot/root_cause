# 23849: [Feature request] Make quantity objects json serializable and deserializable

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#23849](https://github.com/sympy/sympy/issues/23849) |
| **State** | open |
| **Labels** | `printing` |
| **Opened** | 2022-07-28 |
| **Updated** | 2024-08-31 |

## Body

It would be great if SI quantities can be serialized and deserialized from a json string

Note - I am not sure if there is a specification on how to represent quantities in json

### Current behavior

```python
import sympy.physics.units as u
import json

>>>  var = 5 * u.cm
>>> json.dumps(var)
```

### Expected result

Value should be both json serializable and deserialisable 

### Actual result

```python
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
  File "/opt/homebrew/Cellar/python@3.9/3.9.13_1/Frameworks/Python.framework/Versions/3.9/lib/python3.9/json/__init__.py", line 231, in dumps
    return _default_encoder.encode(obj)
  File "/opt/homebrew/Cellar/python@3.9/3.9.13_1/Frameworks/Python.framework/Versions/3.9/lib/python3.9/json/encoder.py", line 199, in encode
    chunks = self.iterencode(o, _one_shot=True)
  File "/opt/homebrew/Cellar/python@3.9/3.9.13_1/Frameworks/Python.framework/Versions/3.9/lib/python3.9/json/encoder.py", line 257, in iterencode
    return _iterencode(o, 0)
  File "/opt/homebrew/Cellar/python@3.9/3.9.13_1/Frameworks/Python.framework/Versions/3.9/lib/python3.9/json/encoder.py", line 179, in default
    raise TypeError(f'Object of type {o.__class__.__name__} '
TypeError: Object of type Mul is not JSON serializable
```

### Operating system

Mac OS X
