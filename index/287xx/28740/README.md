# 28740: Commutator [A_1 + A_2, B_1, B_2] can not expand deeply with comm.expand(commutator=True)!

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#28740](https://github.com/sympy/sympy/issues/28740) |
| **State** | open |
| **Labels** | `physics.quantum` |
| **Opened** | 2025-12-10 |
| **Updated** | 2026-04-11 |

## Body

> I find the expand $[A_1 + A_2, B_1, B_3]$ can not expand to $[A_1, B_1] + [A_1, B_2] + [A_2, B_1] + [A_2, B_2]$, the problem might be
> ```python
>     def _eval_expand_commutator(self, **hints):
>         A = self.args[0]
>         B = self.args[1]
> 
>         if isinstance(A, Add):
>             # [A + B, C]  ->  [A, C] + [B, C]
>             sargs = []
>             for term in A.args:
>                 comm = Commutator(term, B)
>                 if isinstance(comm, Commutator):
>                     comm = comm._eval_expand_commutator()
>                 sargs.append(comm)
>             return Add(*sargs)
>         elif isinstance(B, Add):
>             # [A, B + C]  ->  [A, B] + [A, C]
>             sargs = []
>             for term in B.args:
>                 comm = Commutator(A, term)
>                 if isinstance(comm, Commutator):
>                     comm = comm._eval_expand_commutator()
>                 sargs.append(comm)
>             return Add(*sargs)
> ```
> the `if isinstance(A, Add)` case `return Add(*sargs) `  is not a proper return.  **One must use 
> ```python
> comm.expand(commutator=True).expand(commutator=True)
> ``` 
> to keep A and B both expanded. 

 _Originally posted by @hanqing0521 in [#25824](https://github.com/sympy/sympy/issues/25824#issuecomment-3637399224)_
