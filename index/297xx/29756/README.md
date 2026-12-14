# 29756: AttributeError: module 'sympy' has no attribute 'printing'

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#29756](https://github.com/sympy/sympy/issues/29756) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2026-05-08 |
| **Updated** | 2026-05-08 |

## Body

Hello,when I import cell2location,I met the error.
File 
~/miniconda3/envs/cell2loc_en2/lib/python3.10/site-packages/torchvision/ops/poolers.py:10
      7 from torchvision.ops.boxes import
 box_area
      9 from ..utils import
 _log_api_usage_once
---> 10 from .roi_align import
 roi_align
     13 # copying result_idx_in_level to a specific index in result[]
     14 # is not supported by ONNX tracing yet.
     15 # _onnx_merge_levels() is an implementation supported by ONNX
     16 # that merges the levels to the right indices
     17 @torch.jit.
unused
     18 def _onnx_merge_levels(levels: Tensor, unmerged_results: List[Tensor]) ->
 Tensor:

File 
~/miniconda3/envs/cell2loc_en2/lib/python3.10/site-packages/torchvision/ops/roi_align.py:7
      5 import torch.fx
      6 from torch import
 nn, Tensor
----> 7 from torch._dynamo.utils import
 is_compile_supported
      8 from torch.jit.annotations import
 BroadcastingList2
      9 from torch.nn.modules.utils import
 _pair

File 
~/miniconda3/envs/cell2loc_en2/lib/python3.10/site-packages/torch/_dynamo/__init__.py:3
      1 import torch
----> 3 from . import
 convert_frame, eval_frame, resume_execution
      4 from .backends.registry import
 list_backends, lookup_backend, register_backend
      5 from .callback import
 callback_handler, on_compile_end, on_compile_start

File 
~/miniconda3/envs/cell2loc_en2/lib/python3.10/site-packages/torch/_dynamo/convert_frame.py:31
     29 from torch._C._dynamo.guards import
 GlobalStateGuard
     30 from torch._dynamo.distributed import
 get_compile_pg
---> 31 from torch._dynamo.utils import
 CompileTimeInstructionCounter
     32 from torch._guards import
 compile_context, CompileContext, CompileId, tracing
     33 from torch._logging import
 structured

File 
~/miniconda3/envs/cell2loc_en2/lib/python3.10/site-packages/torch/_dynamo/utils.py:62
     60 import torch._functorch.config
     61 import torch._inductor.config as inductor_config
---> 62 import torch.fx.experimental.symbolic_shapes
     63 import torch.utils._pytree as pytree
     64 from torch import
 fx

File 
~/miniconda3/envs/cell2loc_en2/lib/python3.10/site-packages/torch/fx/experimental/symbolic_shapes.py:5528
   5521     msg +=
 (
   5522         '\n\nThe following call raised this error:\n' +
   5523         ''.join(traceback.StackSummary.from_list([frame_summary]).
format())
   5524
     )
   5525     e.args =
 (msg,)
-> 5528 class _PythonPrinter(sympy.printing.str.
StrPrinter):
   5529     """
   5530     Util printer that replaces sympy symbols with their source-level names
   5531     and renders sympy relational operators (e.g., Eq, Ne, Ge, Le) inline
   5532     (i.e., as ==, !=, >, <).
   5533     """
   5535     def __init__(self
, src_map):

AttributeError: module 'sympy' has no attribute 'printing'
