# 18357: AttributeError thrown with auto_int_to_Integer in IPython

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#18357](https://github.com/sympy/sympy/issues/18357) |
| **State** | open |
| **Labels** | `interactive` |
| **Opened** | 2020-01-16 |
| **Updated** | 2020-01-17 |

## Body

When I run:
```python 
init_session(auto_int_to_Integer=True) 
```
and I try to run any piece of code, an error is thrown and IPython freezes.
This is what the IPython session looks like:
![Annotation 2020-01-16 134354](https://user-images.githubusercontent.com/56358445/72557393-41347d00-3866-11ea-89f3-01f4b4b211f3.png)
and this is the traceback of the error:
```python
[IPKernelApp] ERROR | Exception in message handler:
Traceback (most recent call last):
  File "C:\Users\arifi\Anaconda3\lib\site-packages\ipykernel\kernelbase.py", line 268, in dispatch_shell
    yield gen.maybe_future(handler(stream, idents, msg))
  File "C:\Users\arifi\Anaconda3\lib\site-packages\tornado\gen.py", line 735, in run
    value = future.result()
  File "C:\Users\arifi\Anaconda3\lib\site-packages\tornado\gen.py", line 742, in run
    yielded = self.gen.throw(*exc_info)  # type: ignore
  File "C:\Users\arifi\Anaconda3\lib\site-packages\ipykernel\kernelbase.py", line 541, in execute_request
    user_expressions, allow_stdin,
  File "C:\Users\arifi\Anaconda3\lib\site-packages\tornado\gen.py", line 735, in run
    value = future.result()
  File "C:\Users\arifi\Anaconda3\lib\site-packages\tornado\gen.py", line 209, in wrapper
    yielded = next(result)
  File "C:\Users\arifi\Anaconda3\lib\site-packages\ipykernel\ipkernel.py", line 304, in do_execute
    if res.error_before_exec is not None:
AttributeError: 'NoneType' object has no attribute 'error_before_exec'
```

