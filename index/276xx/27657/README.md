# 27657: Feedback on interactive API reference examples in the SymPy documentation

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#27657](https://github.com/sympy/sympy/issues/27657) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2025-02-24 |
| **Updated** | 2025-02-24 |

## Body

Recently, via #27419, an attempt has been made to render the examples in the API reference section of the SymPy documentation interactive so that they can be executed directly in the browser. This design draws inspiration from the [SymPy Live shell](https://live.sympy.org/) and [SymPy Beta](https://sympy-beta.vercel.app/).

These examples run SymPy code in your browser using a combination of [Pyodide](https://pyodide.org/), an in-browser distribution and port of the Python programming language that comes with support for several packages and libraries running via [WebAssembly](https://webassembly.org/), and [JupyterLite](https://jupyterlite.readthedocs.io/en/stable/), a serverless distribution of the familiar Jupyter interface which can connect to a Pyodide kernel.

> [!TIP]
> All computation happens entirely in your browser, and any files downloaded are stored in your browser's storage. Your data is never sent to the internet or any external server hosted elsewhere.

As this rollout is still new and is expected to mature in the coming time, we'd like to hear about your experience with making use of this addition to the SymPy documentation, from anything and everything under the sun – including, but not limited to the following areas:
- the speed of execution of examples,
- any broken example(s) you might have noticed,
- styling and accessibility issues
- problems loading the examples on a specific device or browser,
- general feedback and suggestions,
- and so on

If you've interacted with any live examples and stumbled across here through the warning text added in the examples, please feel free to drop your thoughts, whether positive or negative – this is a placeholder issue that has been opened with the purpose of gather feedback, which will help us identify any potential issues with this rollout and prioritise bug fixes and potential improvements.

> [!NOTE]
> Based on the nature of your feedback, please consider including the following information in your comment below:
> - your web browser and its version (it's usually available in the "About <...>" section)
> - information about the platform and/or operating system that you're using
> - in case you're reporting an error message, the stack trace copy-pasted from the cell or a link to the broken example

Thank you for stopping by!
