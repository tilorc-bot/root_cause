# 25484: [GSoC] Documenting the Lark LaTeX Parser

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#25484](https://github.com/sympy/sympy/issues/25484) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2023-08-08 |
| **Updated** | 2023-10-13 |

## Body

We need to write some documentation about the new Lark-based LaTeX parser so that people can understand why we rewrote it, and also so that they can understand how to use some of its unique features, such as extending the grammar and dealing with ambiguous expressions.

There are a few things we will need to mention in the docs:
- [x] Mention the new Lark-based LaTeX parser in the documentation, below the ANTLR LaTeX parser documentation. Mention that Lark is a required dependency for using it.
- [x] A clear list of the types of expressions it can parse, and a list of things it cannot parse. This will help potential users save time by letting them know ahead of time whether the usecase they have in mind will work or not, and it will also allow them to figure out whether their intended usecase might work with some minor modifications. For example, if they have some LaTeX code with one or two user-defined commands, replacing those with their stock LaTeX variants will allow them to use that code in the LaTeX parser.
- [ ] What ambiguous expressions are, and how to deal with them. Anyone doing any non-trivial work with the LaTeX parser will wind up running into ambiguous expressions, so having a helpful and detailed guide is key.
- [x] How to extend the LaTeX grammar. One of the big reasons we decided to use Lark was because it allows users to extend grammars at runtime, without too much hassle. However, in order to empower users to do so, we need to have a good guide on what to do.
- [x] All the user-configuration options that are available. This is self-explanatory.
