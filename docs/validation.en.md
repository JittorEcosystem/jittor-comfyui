# Validation

[中文](validation.md) · [English](validation.en.md)

Rendered from the same scope and evidence as the support table; every task has a fixed section.

[支持范围](support.md) · [测试说明](testing.md)

<a id="unit-tests"></a>

## Unit tests

Recorded host: 10 passed, 0 skipped (`python tools/run_host_tests.py`). Pins, the task/scope model, the upstream snapshot and packaging only; no device acceptance.

| Device | Result |
| --- | --- |
| CPU | Unverified |
| NVIDIA / CUDA | Unverified |
| AMD / ROCm | Unverified |
| Ascend | Unverified |

<a id="basic-api-example"></a>

## Basic HTTP API

Upstream example: [`script_examples/basic_api_example.py`](https://github.com/Comfy-Org/ComfyUI/blob/0263e48806e5be43fa926d3961caac29cd268d84/script_examples/basic_api_example.py)

| Device | Result | Uncovered |
| --- | --- | --- |
| CPU | Blocked | The execution tests transitively import the whole model stack (nodes -> comfy.sd -> model_management -> comfy_kitchen); with comfy-aimdo and comfy-kitchen installed the import stops at torch.ops.aten.detach, which compat does not provide |
| NVIDIA / CUDA | Blocked | The execution tests transitively import the whole model stack (nodes -> comfy.sd -> model_management -> comfy_kitchen); with comfy-aimdo and comfy-kitchen installed the import stops at torch.ops.aten.detach, which compat does not provide |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Blocked | The execution tests transitively import the whole model stack (nodes -> comfy.sd -> model_management -> comfy_kitchen); with comfy-aimdo and comfy-kitchen installed the import stops at torch.ops.aten.detach, which compat does not provide |

<a id="websockets-api-example"></a>

## WebSocket API

Upstream example: [`script_examples/websockets_api_example.py`](https://github.com/Comfy-Org/ComfyUI/blob/0263e48806e5be43fa926d3961caac29cd268d84/script_examples/websockets_api_example.py)

| Device | Result | Uncovered |
| --- | --- | --- |
| CPU | Blocked | The execution tests transitively import the whole model stack (nodes -> comfy.sd -> model_management -> comfy_kitchen); with comfy-aimdo and comfy-kitchen installed the import stops at torch.ops.aten.detach, which compat does not provide |
| NVIDIA / CUDA | Blocked | The execution tests transitively import the whole model stack (nodes -> comfy.sd -> model_management -> comfy_kitchen); with comfy-aimdo and comfy-kitchen installed the import stops at torch.ops.aten.detach, which compat does not provide |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Blocked | The execution tests transitively import the whole model stack (nodes -> comfy.sd -> model_management -> comfy_kitchen); with comfy-aimdo and comfy-kitchen installed the import stops at torch.ops.aten.detach, which compat does not provide |

<a id="websockets-api-example-ws-images"></a>

## WebSocket image stream

Upstream example: [`script_examples/websockets_api_example_ws_images.py`](https://github.com/Comfy-Org/ComfyUI/blob/0263e48806e5be43fa926d3961caac29cd268d84/script_examples/websockets_api_example_ws_images.py)

| Device | Result | Uncovered |
| --- | --- | --- |
| CPU | Blocked | The execution tests transitively import the whole model stack (nodes -> comfy.sd -> model_management -> comfy_kitchen); with comfy-aimdo and comfy-kitchen installed the import stops at torch.ops.aten.detach, which compat does not provide |
| NVIDIA / CUDA | Blocked | The execution tests transitively import the whole model stack (nodes -> comfy.sd -> model_management -> comfy_kitchen); with comfy-aimdo and comfy-kitchen installed the import stops at torch.ops.aten.detach, which compat does not provide |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Blocked | The execution tests transitively import the whole model stack (nodes -> comfy.sd -> model_management -> comfy_kitchen); with comfy-aimdo and comfy-kitchen installed the import stops at torch.ops.aten.detach, which compat does not provide |
