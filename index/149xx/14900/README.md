# 14900: Error while executing sympy on R Studio

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#14900](https://github.com/sympy/sympy/issues/14900) |
| **State** | open |
| **Labels** | `external` |
| **Opened** | 2018-07-12 |
| **Updated** | 2019-02-09 |

## Body

 Hello,

I went to this error while executing sympy on R Studio.

```
Error in .jcall("RJavaTools", "Ljava/lang/Object;", "invokeMethod", cl,  : 
  java.io.IOException: Resetting to invalid mark
	at java.io.BufferedInputStream.reset(Unknown Source)
	at org.python.core.ParserFacade.readEncoding(ParserFacade.java:394)
	at org.python.core.ParserFacade.prepBufReader(ParserFacade.java:301)
	at org.python.core.ParserFacade.prepBufReader(ParserFacade.java:356)
	at org.python.core.ParserFacade.parse(ParserFacade.java:200)
	at org.python.core.Py.compile_flags(Py.java:1685)
	at org.python.util.PythonInterpreter.exec(PythonInterpreter.java:172)
	at sun.reflect.NativeMethodAccessorImpl.invoke0(Native Method)
	at sun.reflect.NativeMethodAccessorImpl.invoke(Unknown Source)
	at sun.reflect.DelegatingMethodAccessorImpl.invoke(Unknown Source)
	at java.lang.reflect.Method.invoke(Unknown Source)
	at RJavaTools.invokeMethod(RJavaTools.java:386)

java.io.IOException: java.io.IOException: Resetting to invalid mark 
```
