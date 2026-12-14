# 26562: Rust Codegen doesn't generate public functions

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#26562](https://github.com/sympy/sympy/issues/26562) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2024-05-04 |
| **Updated** | 2024-05-17 |

## Body

I'm trying to generate functions to import them in my code. I haven't managed to get the code generator to make the functions `pub`. If there's a way to do this automatically rather than manually, it'd be of great help.

I have a script generating code to `src/functions.rs`, then using `mod functions`, I'm trying to import them but they are not visible for `src/main.rs`.
