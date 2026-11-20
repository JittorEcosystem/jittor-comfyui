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
| Ascend | Verified |

**Official suites / Ascend**

- `smoke`: 8 collected, 8 passed, 0 failed, 0 skipped; hardware Ascend 910B3 (probe); commit `0263e48806e5`

<a id="basic-api-example"></a>

## Basic HTTP API

Upstream example: [`script_examples/basic_api_example.py`](https://github.com/Comfy-Org/ComfyUI/blob/0263e48806e5be43fa926d3961caac29cd268d84/script_examples/basic_api_example.py)

| Device | Result | Uncovered |
| --- | --- | --- |
| CPU | Blocked | The official execution_test suite passes 8/8 on Ascend; the example tasks still need a running ComfyUI server and model files |
| NVIDIA / CUDA | Blocked | The pinned Jittor run stopped at the cuDNN availability query. With compatibility candidates on Jittor 0ab80932e and the ComfyUI Embedding initialization patch, the original client ran all 20 denoising steps using the full SD1.5 weights on an RTX 4090. It received one 512×512 PNG via HTTP history and view endpoints. The server used --disable-dynamic-vram and --cache-none, with zero cached nodes and zero backend fallback. Slurm 194583. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Blocked | The official execution_test suite passes 8/8 on Ascend; the example tasks still need a running ComfyUI server and model files |

<a id="websockets-api-example"></a>

## WebSocket API

Upstream example: [`script_examples/websockets_api_example.py`](https://github.com/Comfy-Org/ComfyUI/blob/0263e48806e5be43fa926d3961caac29cd268d84/script_examples/websockets_api_example.py)

| Device | Result | Uncovered |
| --- | --- | --- |
| CPU | Blocked | The official execution_test suite passes 8/8 on Ascend; the example tasks still need a running ComfyUI server and model files |
| NVIDIA / CUDA | Blocked | The pinned Jittor run stopped at the cuDNN availability query. With compatibility candidates on Jittor 0ab80932e and the ComfyUI Embedding initialization patch, the original client ran all 20 denoising steps using the full SD1.5 weights on an RTX 4090. It received one 512×512 PNG via WebSocket events and HTTP image retrieval. The server used --disable-dynamic-vram and --cache-none, with zero cached nodes and zero backend fallback. Slurm 194583. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Blocked | The official execution_test suite passes 8/8 on Ascend; the example tasks still need a running ComfyUI server and model files |

<a id="websockets-api-example-ws-images"></a>

## WebSocket image stream

Upstream example: [`script_examples/websockets_api_example_ws_images.py`](https://github.com/Comfy-Org/ComfyUI/blob/0263e48806e5be43fa926d3961caac29cd268d84/script_examples/websockets_api_example_ws_images.py)

| Device | Result | Uncovered |
| --- | --- | --- |
| CPU | Blocked | The official execution_test suite passes 8/8 on Ascend; the example tasks still need a running ComfyUI server and model files |
| NVIDIA / CUDA | Blocked | The pinned Jittor run stopped at the cuDNN availability query. With compatibility candidates on Jittor 0ab80932e and the ComfyUI Embedding initialization patch, the original client ran all 20 denoising steps using the full SD1.5 weights on an RTX 4090. It received one 512×512 PNG via a binary PNG frame over WebSocket. The server used --disable-dynamic-vram and --cache-none, with zero cached nodes and zero backend fallback. Slurm 194583. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Blocked | The official execution_test suite passes 8/8 on Ascend; the example tasks still need a running ComfyUI server and model files |
