# 22419: Multiple dispatch and inheritance

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#22419](https://github.com/sympy/sympy/issues/22419) |
| **State** | open |
| **Labels** | `Uncategorised` |
| **Opened** | 2021-11-04 |
| **Updated** | 2021-11-10 |

## Body

I noticed that if I create abstract base classes and annotate `self` with them, I can "trick" the current `multipledispatch` package of SymPy into behaving as if the dispatching works with inheritance. Note that I used `Printer` as an example here, but the aim is to obtain a dispatcher with similar abilities, not neccesarily replace the printing system. (in particular, since apparently there are plans to completely change the printing system, I'm looking for something that works like the current printing system).

However, I don't really like the interface here. I have to trick the dispatching system into not using the method dispatcher by having it act on a function without `self` and then I need to wrap the resulting dispatcher, since it doesn't use the `__get__` as defined in the method dispatcher. If I use the method dispatcher, it ignores the first argument, thus inheritance based dispatching is made impossible.

In particular, I think an interface along the lines of

```python
class Printer():
    #some way to get an existing dispatcher by name (or create a new one when it does not yet exist)
    _print = dispatch.get('_print')
    #tell it to add it to a dispatcher by given name, not by function name (default would be by function name)
    #if a name is given, return the original function, not the dispatcher (for those who want to keep there dispatched functions)
    @dispatch(name='_print')
    def _print_int(self: PrinterABC, ...): ... #if self has been annotated, use it

#a subclass adding/redefining some of the dispatched functions
class subPrinter():
    #we should not need to also define _print now, since it should be inherited
    @dispatch(name='_print')
    def _print_int(...): ...

#an object that is being dispatched that defines its own function
class hook():
    #tell it to dispatch with the first two arguments reversed
    @dispatchhook(name='_print')
    def _hook_print(...): ...
```
would work for me. Is this something that could be useful to add to the current dispatch package, or should I just keep this to myself?

Currently, it works like this:

```python
from sympy.multipledispatch.core import dispatch
from abc import ABC

class ForwardABC(ABC):
    @classmethod
    def __subclasshook__(cls,C):
        if not C.__name__==cls.name:
            return NotImplemented
        if not C.__module__==cls.module:
            return NotImplemented
        return True
class PrinterABC(ForwardABC):
    name='Printer'
    module=__name__
#note that this must be a subclass of the ABC of whatever the true class is a subclass of too
class subPrinterABC(PrinterABC):
    name='subPrinter'
    module=__name__


def wrap(func):
    def _(self,*args,**kwargs):
        try: 
            self.level[func.__name__]=self.level.get(func.__name__,0)+1
            result= func(self,*args,**kwargs)
        finally:
            self.level[func.__name__]-=1
        return result
    _.register=func.register
    return _

class Printer():
    def __init__(self):
        self.level={}
    @wrap
    @dispatch()
    def _print(): pass

    @_print.register()
    def _print_int(self: PrinterABC, obj: int, something):
        print(' '*4*self.level.get('_print',0)+'int:', obj)

    @_print.register()
    def _print_float(self: PrinterABC, obj: float):
        print(' '*4*self.level.get('_print',0)+'float:',obj)

    @_print.register()
    def _print_list(self: PrinterABC, obj: list):
        print(' '*4*self.level.get('_print',0)+'list:')
        for i in obj:
            self._print(i)

    @_print.register()
    def _print_object(self: PrinterABC, obj: object):
        print(' '*4*self.level.get('_print',0)+'object:',obj.__class__,obj)



class subPrinter(Printer):
    @wrap
    @dispatch()
    def _print(): pass

    @_print.register()
    def _print_float(self: subPrinterABC, obj: float):
        print(' '*4*self.level.get('_print',0)+'subclass float:', obj)



class hookABC(ForwardABC):
    name='hook'
    module=__name__
    
def swap(func):
    def _(self, printer, *args, **kwargs):
        return func(printer, self, *args, **kwargs)
    return _

class hook():
    @dispatch()
    def _print(): pass
    @swap
    @_print.register()
    def _hook_print(printer: PrinterABC, self: hookABC):
        print(' '*4*printer.level.get('_print',0)+'hookprint', self, printer)

c=Printer()
s=subPrinter()

c._print([1,[0.1],"hi"])
s._print([1,[0.1],hook()])

#can still print through accessing the class' print method due to the swap decorator
hook()._hook_print(Printer())
```
```
    list:
        object: <class 'int'> 1
        list:
            float: 0.1
        object: <class 'str'> hi
    list:
        object: <class 'int'> 1
        list:
            subclass float: 0.1
        hookprint <__main__.hook object at 0x7f01d768b390> <__main__.subPrinter object at 0x7f01d768b290>
hookprint <__main__.hook object at 0x7f01def5dc90> <__main__.Printer object at 0x7f01d768b7d0>
```
