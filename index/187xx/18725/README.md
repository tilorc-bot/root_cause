# 18725: Problem with ufuncify when using the square root of 2

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#18725](https://github.com/sympy/sympy/issues/18725) |
| **State** | open |
| **Labels** | `Windows`, `utilities.autowrap` |
| **Opened** | 2020-02-25 |
| **Updated** | 2020-02-26 |

## Body

Hi,

I have an unexpected ufuncify failure in my production code which I have managed to reduce to the following snippet to reproduce.

```python
import sympy
from sympy.utilities.autowrap import ufuncify
from sympy.abc import x, y
import numpy as np
f = ufuncify((x, y), y + sympy.sqrt(2), backend='numpy')
print(type(f))
print(f([1, 2, 3], 2))
print(f(np.arange(5), 3))
```
This produces a failure on my machine (with sympy 1.5.1 and Python 3.6 under Windows). 

```python-traceback
    def _process_files(self, routine):
        command = self.command
        command.extend(self.flags)
        try:
            retoutput = check_output(command, stderr=STDOUT)
        except CalledProcessError as e:
            raise CodeWrapError(
                "Error while executing command: %s. Command output is:\n%s" % (
>                   " ".join(command), e.output.decode('utf-8')))
E           UnicodeDecodeError: 'utf-8' codec can't decode byte 0xff in position 2248: invalid start byte
```
The UnicodeDecodeError is due to the fact that my Windows console is not encoded in utf-8, apparently. If I manually look at what the error consists of, I find the following:

```
running build_ext
running build_src
build_src
building extension "wrapper_module_0" sources
build_src: building npy-pkg config files
No module named \'numpy.distutils._msvccompiler\' in numpy.distutils; trying from distutils
customize MSVCCompiler
customize MSVCCompiler using build_ext
building \'wrapper_module_0\' extension
compiling C sources
C:\\Program Files (x86)\\Microsoft Visual Studio\\2017\\Community\\VC\\Tools\\MSVC\\14.16.27023\\bin\\HostX86\\x64\\cl.exe /c /nologo /Ox /W3 /GL /DNDEBUG /MD -IC:\\Anaconda3\\envs\\pyultim_dev\\lib\\site-packages\\numpy\\core\\include -IC:\\Anaconda3\\envs\\pyultim_dev\\include -IC:\\Anaconda3\\envs\\pyultim_dev\\include -IC:\\Program Files (x86)\\Microsoft Visual Studio\\2017\\Community\\VC\\Tools\\MSVC\\14.16.27023\\ATLMFC\\include -IC:\\Program Files (x86)\\Microsoft Visual Studio\\2017\\Community\\VC\\Tools\\MSVC\\14.16.27023\\include -IC:\\Program Files (x86)\\Windows Kits\\10\\include\\10.0.17763.0\\ucrt -IC:\\Program Files (x86)\\Windows Kits\\10\\include\\10.0.17763.0\\shared -IC:\\Program Files (x86)\\Windows Kits\\10\\include\\10.0.17763.0\\um -IC:\\Program Files (x86)\\Windows Kits\\10\\include\\10.0.17763.0\\winrt -IC:\\Program Files (x86)\\Windows Kits\\10\\include\\10.0.17763.0\\cppwinrt /Tcwrapper_module_0.c /Fobuild\\temp.win-amd64-3.6\\Release\\wrapper_module_0.obj
C:\\Program Files (x86)\\Microsoft Visual Studio\\2017\\Community\\VC\\Tools\\MSVC\\14.16.27023\\bin\\HostX86\\x64\\cl.exe /c /nologo /Ox /W3 /GL /DNDEBUG /MD -IC:\\Anaconda3\\envs\\pyultim_dev\\lib\\site-packages\\numpy\\core\\include -IC:\\Anaconda3\\envs\\pyultim_dev\\include -IC:\\Anaconda3\\envs\\pyultim_dev\\include -IC:\\Program Files (x86)\\Microsoft Visual Studio\\2017\\Community\\VC\\Tools\\MSVC\\14.16.27023\\ATLMFC\\include -IC:\\Program Files (x86)\\Microsoft Visual Studio\\2017\\Community\\VC\\Tools\\MSVC\\14.16.27023\\include -IC:\\Program Files (x86)\\Windows Kits\\10\\include\\10.0.17763.0\\ucrt -IC:\\Program Files (x86)\\Windows Kits\\10\\include\\10.0.17763.0\\shared -IC:\\Program Files (x86)\\Windows Kits\\10\\include\\10.0.17763.0\\um -IC:\\Program Files (x86)\\Windows Kits\\10\\include\\10.0.17763.0\\winrt -IC:\\Program Files (x86)\\Windows Kits\\10\\include\\10.0.17763.0\\cppwinrt /Tcwrapped_code_0.c /Fobuild\\temp.win-amd64-3.6\\Release\\wrapped_code_0.obj
wrapped_code_0.c
wrapped_code_0.c(5): error C2065: \'M_SQRT2\'\xff: identificateur non d\x82clar\x82
error: Command "C:\\Program Files (x86)\\Microsoft Visual Studio\\2017\\Community\\VC\\Tools\\MSVC\\14.16.27023\\bin\\HostX86\\x64\\cl.exe /c /nologo /Ox /W3 /GL /DNDEBUG /MD -IC:\\Anaconda3\\envs\\pyultim_dev\\lib\\site-packages\\numpy\\core\\include -IC:\\Anaconda3\\envs\\pyultim_dev\\include -IC:\\Anaconda3\\envs\\pyultim_dev\\include -IC:\\Program Files (x86)\\Microsoft Visual Studio\\2017\\Community\\VC\\Tools\\MSVC\\14.16.27023\\ATLMFC\\include -IC:\\Program Files (x86)\\Microsoft Visual Studio\\2017\\Community\\VC\\Tools\\MSVC\\14.16.27023\\include -IC:\\Program Files (x86)\\Windows Kits\\10\\include\\10.0.17763.0\\ucrt -IC:\\Program Files (x86)\\Windows Kits\\10\\include\\10.0.17763.0\\shared -IC:\\Program Files (x86)\\Windows Kits\\10\\include\\10.0.17763.0\\um -IC:\\Program Files (x86)\\Windows Kits\\10\\include\\10.0.17763.0\\winrt -IC:\\Program Files (x86)\\Windows Kits\\10\\include\\10.0.17763.0\\cppwinrt /Tcwrapped_code_0.c /Fobuild\\temp.win-amd64-3.6\\Release\\wrapped_code_0.obj" failed with exit status 2
```

It seems the build does not work due to the square root of integer 2 not being found in the compiler symbols.

If I change my code to `sympy.sqrt(2.)` (float 2), it works without an error.

Any thoughts about this?

Thanks in advance for your help.
Florian
